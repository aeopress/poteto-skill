#!/usr/bin/env python3
"""Validate poteto-skill frontmatter, structure, links, lexicons, docs, and index.html."""

from __future__ import annotations

import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
CORE_SKILLS = {"poteto", "be-delusional", "sharpen", "reframe"}
OPTIONAL_SKILLS = {"explain-this"}
EXPECTED_SKILLS = CORE_SKILLS | OPTIONAL_SKILLS
MAX_SKILL_LINES = 130
MAX_SKILL_BYTES = 7000
MAX_DESCRIPTION_BYTES = 1300

LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
FENCE_RE = re.compile(r"```.*?```", re.S)
INLINE_CODE_RE = re.compile(r"`[^`]+`")

BANNED_ZH_TERMS = (
    "—",
    "——",
    "數據",
    "程序",
    "註釋",
    "信息",
    "兼容",
    "鏈接",
    "訪問",
    "調試",
    "窗口",
    "菜單",
    "拖拽",
    "撤銷",
    "快捷鍵",
    "刷新",
    "在線",
    "移動設備",
    "對標",
    "賦能",
    "閉環",
    "抓手",
    "痛點",
    "鏈路",
    "眾所周知",
    "拭目以待",
)


def parse_frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---\n"):
        raise ValueError("missing opening YAML frontmatter delimiter")
    end = text.find("\n---\n", 4)
    if end == -1:
        raise ValueError("missing closing YAML frontmatter delimiter")
    block = text[4:end]
    fields: dict[str, str] = {}
    current_key: str | None = None
    for raw in block.splitlines():
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        if raw.startswith(" ") and current_key:
            fields[current_key] = (fields[current_key] + " " + raw.strip()).strip()
        elif ":" in raw:
            key, val = raw.split(":", 1)
            current_key = key.strip()
            val = val.strip()
            fields[current_key] = "" if val in (">-", ">", "|", "|-") else val
    return fields


def check_markdown_links(md_path: Path, errors: list[str]) -> None:
    raw = md_path.read_text(encoding="utf-8")
    stripped = FENCE_RE.sub("", raw)
    rel = md_path.relative_to(ROOT)
    for match in LINK_RE.finditer(stripped):
        target = match.group(1).strip()
        if not target or target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        path_part = target.split("#", 1)[0].strip()
        if not path_part:
            continue
        resolved = (md_path.parent / path_part).resolve()
        if not resolved.exists():
            errors.append(f"{rel}: broken relative link {target!r}")


def check_lexicons(errors: list[str]) -> int:
    reframe_refs = SKILLS_DIR / "reframe" / "references"
    index_md = reframe_refs / "INDEX.md"
    if not index_md.is_file():
        errors.append("reframe/references: missing INDEX.md")
        return 0

    disk_lexicons = sorted(p.name for p in reframe_refs.glob("*-lexicon.md"))
    index_links = []
    for match in LINK_RE.finditer(index_md.read_text(encoding="utf-8")):
        target = match.group(1).strip()
        if target.endswith("-lexicon.md"):
            index_links.append(Path(target).name)

    if len(index_links) != len(set(index_links)):
        errors.append("reframe/references/INDEX.md: duplicate lexicon links found")
    if sorted(set(index_links)) != disk_lexicons:
        errors.append(
            f"reframe/references/INDEX.md mismatch with disk: index={sorted(set(index_links))} disk={disk_lexicons}"
        )

    total_rows = 0
    per_file_counts: dict[str, int] = {}
    for name in disk_lexicons:
        lex_path = reframe_refs / name
        rows = [line for line in lex_path.read_text(encoding="utf-8").splitlines() if line.startswith("| `")]
        if not rows:
            errors.append(f"reframe/references/{name}: empty lexicon (0 term rows)")
            continue
        seen_terms: set[str] = set()
        for row in rows:
            cols = [c.strip() for c in row.strip().strip("|").split("|")]
            if len(cols) != 3:
                errors.append(f"reframe/references/{name}: expected 3 columns in row {row[:60]!r}")
            elif "->" not in cols[2]:
                errors.append(f"reframe/references/{name}: missing '->' action mapping in {cols[0]}")
            term_key = cols[0].lower()
            if term_key in seen_terms:
                errors.append(f"reframe/references/{name}: duplicate canonical term {cols[0]}")
            seen_terms.add(term_key)
        per_file_counts[name] = len(rows)
        total_rows += len(rows)

    guide_md = ROOT / "docs" / "usage-guide.zh-TW.md"
    if guide_md.is_file():
        guide_text = guide_md.read_text(encoding="utf-8")
        if f"共 {total_rows} 組詞條" not in guide_text:
            errors.append(
                f"docs/usage-guide.zh-TW.md: expected total lexicon count '共 {total_rows} 組詞條'"
            )
        for name, count in per_file_counts.items():
            pattern = re.compile(rf"\|\s*{count}(?:（[^）]*）)?\s*\|[^\n]*{re.escape(name)}")
            if not pattern.search(guide_text):
                errors.append(
                    f"docs/usage-guide.zh-TW.md: lexicon count mismatch for {name} (expected {count})"
                )
    return total_rows


def check_index_html(line_counts: dict[str, int], errors: list[str]) -> None:
    html_path = ROOT / "docs" / "index.html"
    if not html_path.is_file():
        errors.append("docs/index.html: missing")
        return
    html = html_path.read_text(encoding="utf-8")

    core_vals = [line_counts[s] for s in CORE_SKILLS]
    lo, hi = min(core_vals), max(core_vals)
    if f"{lo}–{hi} 行" not in html or f"{lo}-{hi} Lines" not in html:
        errors.append(f"docs/index.html: stat_2 core line range does not match {lo}-{hi}")

    expected_badges = {
        "/poteto": f"{line_counts['poteto']}L",
        "/be-delusional": f"{line_counts['be-delusional']}L",
        "/sharpen": f"{line_counts['sharpen']}L",
        "/reframe": f"{line_counts['reframe']}L + 8 lexicons",
        "/poteto restate": f"{line_counts['restate']}L ref",
        "/poteto interview": f"{line_counts['interview']}L ref",
        "/poteto prototype": f"{line_counts['prototype']}L ref",
        "/poteto audit": f"{line_counts['audit']}L + {line_counts['audit-ablation']}L ref",
        "/explain-this": f"{line_counts['explain-this']}L · opt-in",
    }
    for cmd, badge in expected_badges.items():
        pat = re.compile(
            rf'cmd:\s*"{re.escape(cmd)}".*?lines:\s*"{re.escape(badge)}"',
            re.S,
        )
        if not pat.search(html):
            errors.append(f"docs/index.html: ARSENAL badge mismatch for {cmd!r} (expected {badge!r})")

    scripts = re.findall(r"<script[^>]*>(.*?)</script>", html, re.S)
    if not scripts:
        errors.append("docs/index.html: missing <script> block")
        return
    js_src = "\n".join(scripts)

    node_bin = shutil.which("node")
    if node_bin:
        with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as tf:
            tf.write(js_src)
            js_path = Path(tf.name)
        try:
            res = subprocess.run([node_bin, "--check", str(js_path)], capture_output=True, text=True)
            if res.returncode != 0:
                errors.append(f"docs/index.html JS syntax error: {res.stderr.strip()}")
            smoke = r"""
const fs = require('fs');
const vm = require('vm');
const html = fs.readFileSync(process.argv[1], 'utf8');
const js = fs.readFileSync(process.argv[2], 'utf8');
const i18nAttrs = [...html.matchAll(/data-i18n(?:-html)?="([^"]+)"/g)].map(m => m[1]);
function mkEl(id) {
  const el = {
    id, textContent: '', innerHTML: '', value: '', style: {},
    className: '', classList: { toggle(){}, add(){}, remove(){} },
    children: [],
    appendChild(c){ this.children.push(c); return c; },
    removeChild(c){},
    addEventListener(ev, fn){ this._ev = this._ev || {}; this._ev[ev] = fn; },
    querySelector(){ return mkEl('sub'); },
    querySelectorAll(){ return []; },
    getAttribute(){ return ''; },
    select(){}
  };
  return el;
}
const byId = {};
const doc = {
  documentElement: { lang: '' },
  body: mkEl('body'),
  getElementById(id){ return byId[id] || (byId[id] = mkEl(id)); },
  createElement(t){ return mkEl(t); },
  querySelectorAll(){ return []; },
  execCommand(){ return false; }
};
const ctx = {
  window: { location: { search: '' } },
  document: doc,
  navigator: { language: 'zh-TW' },
  localStorage: {
    getItem(){ throw new Error('SecurityError'); },
    setItem(){ throw new Error('SecurityError'); }
  },
  URLSearchParams,
  setTimeout,
  console
};
vm.runInNewContext(js, ctx);
const uiMatch = js.match(/const UI = (\{[\s\S]*?\n  \});/);
if (!uiMatch) throw new Error('UI object not found');
const UI = vm.runInNewContext('(' + uiMatch[1] + ')');
const zhKeys = Object.keys(UI['zh-TW']).sort();
const enKeys = Object.keys(UI['en']).sort();
if (JSON.stringify(zhKeys) !== JSON.stringify(enKeys)) {
  throw new Error('UI zh-TW and en keys diverge');
}
for (const k of i18nAttrs) {
  if (!(k in UI['zh-TW']) || !(k in UI['en'])) throw new Error('Missing i18n key: ' + k);
}
// Verify fallback copy does not set copied when execCommand returns false
doc.getElementById('install-code').textContent = 'git clone example';
const copyBtn = doc.getElementById('copy-install-btn');
copyBtn.textContent = 'ORIG';
copyBtn._ev.click({ currentTarget: copyBtn });
if (copyBtn.textContent !== 'ORIG') {
  throw new Error('fallbackCopy reported success when execCommand returned false');
}
"""
            smoke_res = subprocess.run(
                [node_bin, "-e", smoke, str(html_path), str(js_path)],
                capture_output=True,
                text=True,
            )
            if smoke_res.returncode != 0:
                errors.append(f"docs/index.html runtime smoke failed: {smoke_res.stderr.strip()}")
        finally:
            js_path.unlink(missing_ok=True)


def check_zh_prose(errors: list[str]) -> None:
    for rel in ("README.zh-TW.md", "docs/usage-guide.zh-TW.md"):
        p = ROOT / rel
        if not p.is_file():
            continue
        cleaned = FENCE_RE.sub("", p.read_text(encoding="utf-8"))
        for idx, raw_line in enumerate(cleaned.splitlines(), 1):
            if raw_line.strip() == "---":
                errors.append(f"{rel}:{idx}: horizontal divider '---' found")
            line = INLINE_CODE_RE.sub("", raw_line)
            for term in BANNED_ZH_TERMS:
                if term in line:
                    errors.append(f"{rel}:{idx}: disallowed term/punctuation {term!r}")


def validate() -> list[str]:
    errors: list[str] = []
    found = {p.name for p in SKILLS_DIR.iterdir() if p.is_dir()}
    if found != EXPECTED_SKILLS:
        errors.append(
            f"skill dirs mismatch: found={sorted(found)} expected={sorted(EXPECTED_SKILLS)}"
        )

    line_counts: dict[str, int] = {}
    for skill_name in sorted(EXPECTED_SKILLS):
        skill_dir = SKILLS_DIR / skill_name
        skill_md = skill_dir / "SKILL.md"
        if not skill_md.is_file():
            errors.append(f"{skill_name}: missing SKILL.md")
            continue

        raw_bytes = skill_md.read_bytes()
        text = raw_bytes.decode("utf-8")
        lines = text.splitlines()
        line_counts[skill_name] = len(lines)
        if len(lines) > MAX_SKILL_LINES:
            errors.append(
                f"{skill_name}/SKILL.md: {len(lines)} lines exceeds lean cap {MAX_SKILL_LINES}"
            )
        if len(raw_bytes) > MAX_SKILL_BYTES:
            errors.append(
                f"{skill_name}/SKILL.md: {len(raw_bytes)} bytes exceeds cap {MAX_SKILL_BYTES}"
            )

        try:
            fm = parse_frontmatter(text)
        except ValueError as exc:
            errors.append(f"{skill_name}/SKILL.md: {exc}")
            continue

        if fm.get("name") != skill_name:
            errors.append(
                f"{skill_name}/SKILL.md: frontmatter name={fm.get('name')!r} != dir {skill_name!r}"
            )
        desc = fm.get("description", "")
        if len(desc) < 40:
            errors.append(f"{skill_name}/SKILL.md: description too short")
        if len(desc.encode("utf-8")) > MAX_DESCRIPTION_BYTES:
            errors.append(
                f"{skill_name}/SKILL.md: description {len(desc.encode('utf-8'))}B exceeds {MAX_DESCRIPTION_BYTES}B"
            )
        if "USE WHEN:" not in desc:
            errors.append(f"{skill_name}/SKILL.md: description missing 'USE WHEN:' triggers")

    refs_dir = SKILLS_DIR / "poteto" / "references"
    poteto_ref_map = {
        "axioms.md": "axioms",
        "restate.md": "restate",
        "interview.md": "interview",
        "prototype-plan.md": "prototype",
        "audit.md": "audit",
        "audit-ablation.md": "audit-ablation",
    }
    for ref, key in poteto_ref_map.items():
        ref_path = refs_dir / ref
        if not ref_path.is_file():
            errors.append(f"poteto/references: missing {ref}")
        else:
            line_counts[key] = len(ref_path.read_text(encoding="utf-8").splitlines())

    check_lexicons(errors)

    explain_dir = SKILLS_DIR / "explain-this"
    for required in (
        "LICENSE",
        "references/interview.md",
        "references/learner-template.md",
        "references/quiz.md",
        "references/review.md",
        "references/adapters/paper.md",
        "references/adapters/article.md",
        "references/adapters/code.md",
        "scripts/sm2.ts",
        "scripts/scan-signals.ts",
    ):
        if not (explain_dir / required).is_file():
            errors.append(f"explain-this: missing {required}")

    # Check all tracked/published Markdown relative links (excluding _docs.local)
    md_files = [ROOT / "README.md", ROOT / "README.zh-TW.md", ROOT / "docs" / "usage-guide.zh-TW.md"]
    md_files.extend(sorted(SKILLS_DIR.rglob("*.md")))
    for md in md_files:
        if md.is_file():
            check_markdown_links(md, errors)

    if len(line_counts) >= len(EXPECTED_SKILLS) + len(poteto_ref_map):
        check_index_html(line_counts, errors)

    check_zh_prose(errors)
    return errors


def main() -> int:
    errors = validate()
    if errors:
        for err in errors:
            print(f"[FAIL] {err}", file=sys.stderr)
        return 1
    print(f"[OK] Validated {len(EXPECTED_SKILLS)} skills, lexicons, docs, and docs/index.html in {ROOT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
