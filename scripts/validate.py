#!/usr/bin/env python3
"""Validate poteto-skill frontmatter, structure, relative links, and conciseness."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
CORE_SKILLS = {"poteto", "be-delusional", "sharpen", "reframe"}
OPTIONAL_SKILLS = {"explain-this"}
EXPECTED_SKILLS = CORE_SKILLS | OPTIONAL_SKILLS
MAX_SKILL_LINES = 130

LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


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
        if not raw.strip():
            continue
        if raw.startswith(" ") and current_key:
            fields[current_key] = (fields[current_key] + " " + raw.strip()).strip()
        elif ":" in raw:
            key, val = raw.split(":", 1)
            current_key = key.strip()
            val = val.strip()
            fields[current_key] = "" if val in (">-", ">", "|", "|-") else val
    return fields


def validate() -> list[str]:
    errors: list[str] = []
    found = {p.name for p in SKILLS_DIR.iterdir() if p.is_dir()}
    if found != EXPECTED_SKILLS:
        errors.append(
            f"skill dirs mismatch: found={sorted(found)} expected={sorted(EXPECTED_SKILLS)}"
        )

    for skill_name in sorted(EXPECTED_SKILLS):
        skill_dir = SKILLS_DIR / skill_name
        skill_md = skill_dir / "SKILL.md"
        if not skill_md.is_file():
            errors.append(f"{skill_name}: missing SKILL.md")
            continue

        text = skill_md.read_text(encoding="utf-8")
        lines = text.splitlines()
        if len(lines) > MAX_SKILL_LINES:
            errors.append(
                f"{skill_name}/SKILL.md: {len(lines)} lines exceeds lean cap {MAX_SKILL_LINES}"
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
        if "USE WHEN:" not in desc:
            errors.append(f"{skill_name}/SKILL.md: description missing 'USE WHEN:' triggers")

        for match in LINK_RE.finditer(text):
            target = match.group(1).strip()
            if target.startswith(("http://", "https://", "#")):
                continue
            resolved = (skill_dir / target).resolve()
            if not resolved.exists():
                errors.append(
                    f"{skill_name}/SKILL.md: broken relative link {target!r}"
                )

    refs_dir = SKILLS_DIR / "poteto" / "references"
    poteto_refs = (
        "axioms.md",
        "restate.md",
        "interview.md",
        "prototype-plan.md",
        "audit.md",
        "audit-ablation.md",
    )
    for ref in poteto_refs:
        ref_path = refs_dir / ref
        if not ref_path.is_file():
            errors.append(f"poteto/references: missing {ref}")
            continue
        for match in LINK_RE.finditer(ref_path.read_text(encoding="utf-8")):
            target = match.group(1).strip()
            if target.startswith(("http://", "https://", "#")):
                continue
            if not (refs_dir / target).resolve().exists():
                errors.append(f"poteto/references/{ref}: broken relative link {target!r}")

    reframe_refs = SKILLS_DIR / "reframe" / "references"
    expected_reframe_refs = (
        "INDEX.md",
        "ui-ux-lexicon.md",
        "swe-systems-lexicon.md",
        "writing-lexicon.md",
        "learning-pkm-lexicon.md",
        "k12-edtech-lexicon.md",
        "genai-media-avatar-lexicon.md",
        "llm-posttrain-data-lexicon.md",
        "speech-audio-lexicon.md",
    )
    for ref in expected_reframe_refs:
        if not (reframe_refs / ref).is_file():
            errors.append(f"reframe/references: missing {ref}")
    index_md = reframe_refs / "INDEX.md"
    if index_md.is_file():
        for match in LINK_RE.finditer(index_md.read_text(encoding="utf-8")):
            target = match.group(1).strip()
            if target.startswith(("http://", "https://", "#")):
                continue
            if not (reframe_refs / target).resolve().exists():
                errors.append(f"reframe/references/INDEX.md: broken relative link {target!r}")

    explain_dir = SKILLS_DIR / "explain-this"
    for required in (
        "LICENSE",
        "references/interview.md",
        "references/learner-template.md",
        "references/quiz.md",
        "references/review.md",
        "scripts/sm2.ts",
    ):
        if not (explain_dir / required).is_file():
            errors.append(f"explain-this: missing {required}")

    return errors


def main() -> int:
    errors = validate()
    if errors:
        for err in errors:
            print(f"[FAIL] {err}", file=sys.stderr)
        return 1
    print(f"[OK] Validated {len(EXPECTED_SKILLS)} skills and all references in {SKILLS_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
