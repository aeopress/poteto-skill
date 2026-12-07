---
name: poteto
description: >-
  Prompt-craft and AI-collaboration toolkit distilled from Lauren Tan (@poteto)
  plus Move 37 structural reframing. Routes any task to the sharpest mode:
  be-delusional (10x-100x target + invariant + proof bar), sharpen (deeper expert
  version, not bigger), reframe (vocabulary unlock or 3-move structural reframing),
  restate (plain-language alignment before acting), interview (one-question-at-a-time
  spec discovery), prototype-plan (2-3 parallel runnable experiments instead of
  abstract debates), or audit (read-only byte-size 3-bucket triage + A1-A6
  pruning of prompts, skills, specs, and rules, plus optional --ablate blinded
  ablation eval). Enforces 4-element crisp prompts, anti-quick-fix discipline,
  and codebase-as-memory guardrails.
  USE WHEN: /poteto, "poteto", "upgrade this prompt", "restate my goal",
  "interview me before building", "prototype instead of planning", "audit my prompts",
  "prune CLAUDE.md", "ablate my skills", "stop quick fixes", 提示詞升級、先複述對齊、
  反向採訪、原型即規劃、規則健檢、精簡提示詞檔、消融評測、上下文健檢、反小修小補、用 @poteto 心法重寫.
---

# Poteto Prompt Craft

Turn vague, timid, or under-specified asks into sharp, verifiable prompts and
alignment loops. Stronger models reward shorter, higher-leverage instructions—not
bloated checklists.

## Mirror Input Language

- Match the user's language in both analysis and rewritten prompts.
- For Traditional Chinese input, write natural Taiwan usage (檔案、資料、程式、最佳化、除錯) while keeping exact English domain/technical terms.

## Execution & Stop Rule

- **Default: stop before executing.** Output the analysis and rewritten prompt
  (or alignment/plan proposal) and wait for approval.
- Only proceed directly into execution when the user explicitly adds `--run` or
  says to execute immediately (e.g., 「改完直接跑」「直接執行」).
- **Never auto-run `restate`, `interview`, or `audit`.** Alignment, discovery,
  and read-only rule audits always wait for the user's reply.

## Mode Routing

Inspect the user's explicit subcommand or intent. If no task text follows, use
the most recent request in the conversation (or ask for it in one line and stop).
**Fast exit ("start with nothing")**: when called via `/poteto` without a named
mode and the task is already concrete, bounded, and verifiable (or a routine
mechanical edit), tell the user in one line that it is sharp enough to run
as-is—do not rewrite for the sake of using the toolkit.
Inside a codebase, briefly inspect relevant files, benchmarks, tests, or git log
first so outputs cite real surfaces instead of guesses.

| Mode | Trigger / When to pick | Detailed guide |
| --- | --- | --- |
| `delusional` | Task is timid or incremental ("make it a bit faster / cleaner"); push 10x-100x on the same axis with a hard invariant and proof bar. | Sibling `../be-delusional/SKILL.md` |
| `sharpen` | Task is shallow or generic; deepen via top-expert moves, rawest primary material, named methods/tools, and external verification without expanding scope. | Sibling `../sharpen/SKILL.md` |
| `reframe` | User lacks domain vocabulary OR jumped straight to a preconceived solution; unlock 8-12 expert terms or compare 3 structurally distinct moves (Direct / Upstream Elimination / Move 37). | Sibling `../reframe/SKILL.md` |
| `restate` | Context is long, messy, or high-stakes; restate goal, problem, and flow in plain language before touching anything. | [references/restate.md](./references/restate.md) |
| `interview` | Implicit rules, edge cases, or decision criteria are still in the user's head; interview one question at a time, then test understanding with concrete examples. | [references/interview.md](./references/interview.md) |
| `prototype` | Team or agent is debating abstract plans without code; design 2-3 minimal runnable prototypes with Pass/Fail experiments. | [references/prototype-plan.md](./references/prototype-plan.md) |
| `audit` | Repo prompts, skills, `AGENTS.md`/`CLAUDE.md`, spec docs, or harness rules feel bloated or unproven; run read-only byte-size 3-bucket triage + 6-check audit (`A1`-`A6`), plus optional `--ablate` blinded ablation eval. | [references/audit.md](./references/audit.md) |

When the user calls `/poteto` without naming a mode, diagnose the bottleneck in
one sentence, pick the single sharpest mode above, read its guide, and run it.
If two modes chain naturally (e.g. `restate` then `delusional`), run only the
first one and suggest the next step in one line.

## Shared Axioms (Always Active)

Read [references/axioms.md](./references/axioms.md) when auditing prompt quality
or advising on workflow guardrails. Apply these three rules in every mode:

1. **4-Element Crisp Prompt (`be empirical`)**: Every rewritten prompt stays
   tight and hits four hard elements: (a) concrete target, (b) Pass/Fail
   acceptance criterion, (c) empirical execution evidence (raw before/after
   metrics, test output with no deleted/skipped assertions, fail-then-pass logs
   for fixes), (d) explicit boundary/invariant.
2. **Quick Fixes Considered Harmful**: Never optimize for "smallest/fastest patch"
   when a root fix is warranted—band-aid code gets copied by every future agent.
3. **Codebase Is Memory**: If the user is correcting the same agent mistake for
   the second time, recommend encoding the constraint higher up the trust-leverage
   pyramid (`Architecture & types > Lint/CI/formal checks > Prompt/Skill prose >
   Manual review`) instead of adding another prose rule.
