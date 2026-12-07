# Mode: Audit (Rule, Skill & Spec Pruning + Empirical Ablation)

Audit unstructured agent-facing text in a repo so enforceable rules move into
code, types, lints, and tests, and surviving prose earns its context window.
Read-only until the user approves specific edits or ablation runs.

## Stage 1: Static Inventory, 3-Bucket Triage & A1–A6 Checks

1. **Inventory every surface with exact byte size** (skip `node_modules`,
   `.venv`, `dist`, `.git`, and intentionally bad test fixtures). Separate two
   asset classes before triaging:
   - **Dev-time agent rules (eligible for pruning)**: `AGENTS.md`, `CLAUDE.md`,
     `GEMINI.md`, `.cursorrules`, `.cursor/rules/`, `.agents/`, `.claude/`,
     `.codex/`, agent-only `MEMORY.md`, and internal agent-only spec docs.
   - **Product deliverables & runtime app assets (protect from deletion)**:
     public `README`/guides, published `skills/` in a skill/plugin repo, and
     customer-facing app `system prompt` builders or external MCP tool schemas.
     Audit these only for `A5` (cache-breaking) and contradictions (`A6`); never
     recommend deleting a published asset unless an equivalent installed entry
     point and behavior are proven intact.
2. **Triage every claim in dev-time rules into three buckets** (unified actions:
   `promote`, `remove`, `rewrite`, `dedupe`, `test`):
   - **Restates code or types (`remove` / `A6`)** — Repeats layouts, signatures,
     or schemas already explicit in code/types. *Exempt*: human/compliance/ADR
     specs or authoritative contracts lacking an independent test catching the
     same boundary error (generate from types or drop from default agent load
     instead of deleting).
   - **Mechanically enforceable (`promote` / `A1`)** — Formatting, naming,
     banned imports, or invariants convertible into types, linters, pre-commit,
     or CI tests; enforce in code first, then remove prose. *Exempt*: taste or
     workflow preferences, and **runtime irreversible-I/O guardrails** (prod DB
     writes, destructive shell, secret exfiltration) unless already hard-blocked
     by runtime sandbox/permissions (post-hoc CI alone cannot stop live shell
     side effects).
   - **Irreducible judgment call (`keep` if concise, else `test`)** — Taste,
     approval gates, or trade-offs automation cannot catch; send contested or
     unproven prose to `Needs a test` / Stage 2 `--ablate`.
3. **Run checks `A2`–`A6` in full on each surface** (strict: never flag ordinary
   phrasing that breaks no check; `A1` is covered by Bucket 2 above):
   - **A2. Scope-less absolutes or stale cautions (`rewrite` / `remove`)** —
     Undated workarounds or bare `NEVER` / `ALWAYS` lacking scope, reason, or
     exception. *Do not flag*: confirmation gates for risky/irreversible actions
     or scoped rules with clear rationale.
   - **A3. Stale defensive micromanagement (`remove` / `test`)** — Step-by-step
     boilerplate, hard mechanical prose limits, in-prompt token budgets, or
     "think less" lines. *Do not flag*: audience, tone, or output-format specs.
   - **A4. Standing delegation rules (`test` / `remove`)** — Blanket rules
     forcing subagents on every step or file. *Do not flag*: orchestrator skills
     (mark `test`) or rules limiting unnecessary delegation.
   - **A5. Cache-breaking harness mutations (`rewrite`)** — Rebuilding system
     prompts per turn with dynamic timestamps, adding/removing tools mid-run, or
     editing prior messages/tool results in place. *Do not flag*: append-only
     history or explicit compaction.
   - **A6. Conflicts, dead restatements & bloat (`dedupe` / `remove`)** —
     Contradictory rules across configs, dead code restatements, or narrative
     stories bloating a `SKILL.md`.
4. **Deliver a four-part read-only report**:
   - **Inventory & Summary**: Table of *every* audited file with exact byte
     size, total context bytes, 3-bucket counts, and `A1`–`A6` counts.
   - **Findings** (ordered by cost/risk): Clickable `file:line`, exact quote,
     bucket + check ID, one-line rationale, action (`promote`/`remove`/`rewrite`
     /`dedupe`/`test`), and concrete replacement.
   - **Needs a test (Stage 2 candidates)**: Surviving rules/skills whose lift is
     unproven and warrant blinded ablation before keeping.
   - **Clean & Skipped surfaces**: Zero-finding files, protected product assets,
     and skipped fixtures with reasons.
5. **Hard Stop Rule**: Edit nothing and launch no ablation runs automatically,
   even if `--run` was passed. Ask which numbered findings to apply first, and
   whether to run Stage 2 blinded ablation on surviving candidates.

## Stage 2: Blinded Ablation Eval (On-Demand)

When the user passes `--ablate` or approves testing surviving candidates, read
[audit-ablation.md](./audit-ablation.md). Skip reading it for static audits.
