# Mode: Audit (Prompt & Instruction-File Pruning)

Audit a repository's prompts, skills, memory notes, and harness instructions for
stale defensive rules, cache-breaking patterns, and prose rules that belong in
code, types, lint, or CI. Read-only until the user approves specific edits.

## When to Use

- `AGENTS.md`, `CLAUDE.md`, `SKILL.md`, or system prompts have grown noisy over
  multiple model generations.
- Triggered via `/poteto audit`, "audit my prompts", "prune CLAUDE.md",
  「規則健檢」「精簡提示詞檔」.

## Steps

1. **Inventory every instruction surface first** (skip `node_modules`, `.venv`,
   `dist`, `.git`, and test fixtures containing intentionally bad prompts):
   - Repo rules: `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.cursorrules`.
   - Agent & skill files: `skills/*/SKILL.md`, `.agents/`, `.claude/`, `.codex/`.
   - Memory & notes: `MEMORY.md`, durable handoff or persistent rule notes.
   - Code & harness prompts: system prompt builders, tool/MCP descriptions, and
     request-loop code that mutates messages or injects dynamic metadata.
2. **Read each surface in full** and audit against six model-agnostic checks.
   Keep findings strict: do not flag ordinary phrasing that breaks no check.
   - **A1. Prose rule belonging in code or CI (`promote`)** — Repeated prose
     enforcing formatting, naming, banned imports, or invariants. Propose moving
     it up the trust-leverage pyramid (types, lint rule, pre-commit, or test).
     *Do not flag*: taste, tone, or human workflow preferences.
   - **A2. Scope-less absolute rules or stale cautions (`rewrite` / `remove`)**
     — Undated incident workarounds or bare `NEVER` / `ALWAYS` rules with no
     scope, reason, or exception. *Do not flag*: confirmation gates for risky or
     irreversible actions, or rules that state scope and reason.
   - **A3. Stale defensive micromanagement (`remove` / `test`)** — Step-by-step
     boilerplate, hard mechanical prose limits (e.g., max words per sentence),
     in-prompt token budgets, or "think less / skip reasoning" lines.
     *Do not flag*: audience, tone, or output-format requirements.
   - **A4. Standing delegation rules (`test` / `remove`)** — Blanket rules
     forcing subagents on every step or file. *Do not flag*: dedicated
     orchestrator skills (mark `test` instead of `remove`) or rules limiting
     unnecessary delegation.
   - **A5. Cache-breaking harness mutations (`rewrite`)** — Rebuilding system
     prompts per turn with changing timestamps, adding/removing tools mid-run,
     or editing earlier messages/tool results in place. *Do not flag*:
     append-only history or explicit compaction.
   - **A6. Rule conflicts and bloat (`dedupe` / `remove`)** — Contradictory
     instructions across config files, or long narrative stories bloating a
     `SKILL.md`.
3. **Deliver a four-part read-only report**:
   - **Summary**: Surfaces read, finding counts by check (`A1`–`A6`).
   - **Findings** (ordered by cost or risk): Clickable `file:line`, exact quote,
     check ID, one-line rationale, action (`promote`, `remove`, `rewrite`,
     `dedupe`, or `test`), and concrete proposed replacement.
   - **Needs a test**: Lines whose removal requires before/after empirical
     verification rather than static deletion.
   - **Clean & Skipped surfaces**: Paths audited with zero findings, plus
     skipped fixtures with reasons.
4. **Hard Stop Rule**: Edit nothing automatically—even if `--run` was passed.
   Ask which numbered findings to apply, then edit only those.
