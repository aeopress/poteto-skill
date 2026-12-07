# Mode: Audit (Prompt, Rule & Spec Pruning + Empirical Ablation)

Audit all unstructured agent-facing text in a repository (`AGENTS.md`, `CLAUDE.md`,
skills, cursor rules, architecture/spec markdown docs, memory notes, and harness
prompts) to replace as much as possible with executable code, types, lints, and
tests—and prove what surviving text earns its context window. Read-only until
the user approves specific edits or ablation runs.

## When to Use

- `AGENTS.md`, `CLAUDE.md`, `SKILL.md`, cursor rules, architecture/spec docs, or
  system prompts have grown noisy, stale, or counterproductive.
- Triggered via `/poteto audit`, `/poteto audit --ablate`, "audit my prompts",
  "prune CLAUDE.md", "ablate my skills", 「規則健檢」「精簡提示詞檔」「消融評測」
  「上下文健檢」.

## Stage 1: Static Inventory, 3-Bucket Triage & A1–A6 Checks

1. **Inventory every agent-facing text surface with exact byte size** (skip
   `node_modules`, `.venv`, `dist`, `.git`, and test fixtures containing
   intentionally bad prompts; keep human-facing product docs such as public
   `README` files or published skill deliverables distinct from internal
   agent-facing rules):
   - Repo rules: `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.cursorrules`,
     `.cursor/rules/`.
   - Agent & skill files: `skills/*/SKILL.md`, `.agents/`, `.claude/`, `.codex/`.
   - Agent-facing architecture, spec & memory docs: `MEMORY.md`, durable handoff
     notes, and internal architecture/spec markdown docs written for agents.
   - Code & harness prompts: system prompt builders, tool/MCP descriptions, and
     request-loop code that mutates messages or injects dynamic metadata.
2. **Triage every claim into three buckets** (`@poteto` context-window filter):
   - **Restates code or types (`delete`)** — Prose repeating file layouts,
     signatures, schemas, or logic already explicit in code or types; delete so
     it cannot rot and mislead models.
   - **Mechanically enforceable (`promote`)** — Rules convertible into a linter,
     compiler check, typed API, CI gate, or test; enforce in code first, then
     delete the prose.
   - **Irreducible judgment call (`keep` or `ablate`)** — Taste, workflow gates,
     or trade-offs automation cannot catch; keep only if concise, and send
     non-obvious or contested prose to `Needs a test` / Stage 2 ablation.
3. **Read each surface in full** and run six cross-model checks. Keep findings
   strict: do not flag ordinary phrasing that breaks no check.
   - **A1. Prose rule belonging in code or CI (`promote`)** — Repeated prose
     enforcing formatting, naming, banned imports, or invariants. Move it up the
     trust-leverage pyramid (types, lint rule, pre-commit, or test). *Do not
     flag*: taste, tone, or human workflow preferences.
   - **A2. Scope-less absolute rules or stale cautions (`rewrite` / `remove`)**
     — Undated incident workarounds or bare `NEVER` / `ALWAYS` rules with no
     scope, reason, or exception. *Do not flag*: confirmation gates for risky or
     irreversible actions, or rules that state scope and reason.
   - **A3. Stale defensive micromanagement (`remove` / `test`)** — Step-by-step
     boilerplate, hard mechanical prose limits (e.g., max words per sentence),
     in-prompt token budgets, or "think less / skip reasoning" lines. *Do not
     flag*: audience, tone, or output-format requirements.
   - **A4. Standing delegation rules (`test` / `remove`)** — Blanket rules
     forcing subagents on every step or file. *Do not flag*: dedicated
     orchestrator skills (mark `test` instead of `remove`) or rules limiting
     unnecessary delegation.
   - **A5. Cache-breaking harness mutations (`rewrite`)** — Rebuilding system
     prompts per turn with changing timestamps, adding/removing tools mid-run,
     or editing earlier messages/tool results in place. *Do not flag*:
     append-only history or explicit compaction.
   - **A6. Dead restatements, conflicts & bloat (`dedupe` / `remove`)** —
     Contradictory instructions across config files, prose restating code/types,
     or long narrative stories bloating a `SKILL.md`.
4. **Deliver a four-part read-only report**:
   - **Inventory & Summary**: Table of every audited surface with byte size,
     total context bytes, 3-bucket claim counts, and finding counts (`A1`–`A6`).
   - **Findings** (ordered by cost or risk): Clickable `file:line`, exact quote,
     bucket + check ID, one-line rationale, action (`promote`, `remove`,
     `rewrite`, `dedupe`, or `test`), and concrete proposed replacement.
   - **Needs a test (Stage 2 ablation candidates)**: Concise surviving rules,
     docs, or skills whose lift is unproven and require blinded ablation before
     keeping.
   - **Clean & Skipped surfaces**: Zero-finding files, out-of-scope human
     product docs, and skipped fixtures with reasons.
5. **Hard Stop Rule**: Edit nothing and launch no ablation runs automatically,
   even if `--run` was passed. Ask which numbered findings to apply first, and
   whether to run Stage 2 blinded ablation on the surviving text.

## Stage 2: Blinded Ablation Eval (On-Demand)

When the user passes `--ablate` or asks to empirically prove which surviving
instructions/skills earn their context window, read
[audit-ablation.md](./audit-ablation.md) and follow its protocol. Skip reading
it for routine static audits.
