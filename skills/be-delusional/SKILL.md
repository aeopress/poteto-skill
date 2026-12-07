---
name: be-delusional
description: >-
  Escalate a timid or incremental task by 10x-100x on the same axis—turning
  modest tweaks into aggressive, concrete, verifiable asks inspired by Lauren
  Tan (@poteto). Lays out the tame ceiling, order-of-magnitude lever (10x-100x
  leap, radical subtraction, total systematization, or exhaustive proof /
  counterexample), hard invariant, and proof bar with an honest floor, then
  rewrites the prompt and stops for approval.
  USE WHEN: /be-delusional, "be delusional", "10x this", "100x this prompt",
  "push this harder", "stop quick fixes", 妄想級目標、拉高量級、別小修小補、
  刪掉一半程式碼、全面系統化.
  NOT FOR: routine mechanical edits, unrelated feature bloat, strictly minimal
  conservative patches, or untested high-risk production paths unless staged
  behind baseline tests first.
---

# Be Delusional

Incremental prompts get incremental patches, and "minimal/quickest fix" asks
breed copy-pasted band-aids. Push the target by an order of magnitude on the
**same axis**, locked to an unbreakable invariant and an objective proof bar.

Calibrate ambition to `@poteto`'s bar (scale examples, not fixed quotas—size the
target to real headroom):
- "make this 100x faster"
- "delete half the codebase without breaking anything"
- "turn every bug we've ever fixed into a property test"
- "find all implicit invariants, formally prove them or find counterexamples"

## Input & Grounding

- Use whatever follows `/be-delusional`, or the most recent request in this
  conversation (if none, ask for the task in one line and stop).
- Inside a codebase, inspect target files, `git status --porcelain`, benchmarks,
  git log, and actual test coverage first so baselines are real.
- **Mirror input language**: match the user's language (for Traditional Chinese,
  use natural Taiwan engineering phrasing; avoid dramatic slang or clichés).

## Guardrails

- **Same axis, zero scope creep**: Escalate speed, simplicity, coverage, cost,
  or rigor—never bolt on unrelated features.
- **Empirical proof, zero reward hacking (`be empirical`)**: Forbid deleting,
  skipping, or weakening existing or newly added tests/assertions. Demand raw
  before/after metrics, test counts, and execution logs—never verbal claims.
- **Reject band-aid framing**: Replace "smallest/fastest patch" thinking with
  root-cause elimination or structural simplification.
- **Two-way test gate (all large rewrites & 10x leaps)**:
  - *Thin coverage* (core business paths lack behavior assertions: zero tests,
    single smoke test, or key branches uncovered): stage Phase 1 first—lock
    preserved contracts with characterization/golden tests, and lock known bugs
    being fixed with **red-to-green** failing reproduction tests (never freeze a
    known bug into an unbreakable golden assertion).
  - *Strong coverage* (an existing suite already covers core paths and edges):
    skip full-module Phase 1 blocking; enter the aggressive rewrite directly and
    add targeted tests only for uncovered helpers actually touched.
- **Safe isolation & pre-merge sign-off**: Run large rewrites in a dedicated
  branch or `git worktree` (if `git status --porcelain` shows uncommitted or
  concurrent edits, isolate in a separate directory and confirm the intended
  baseline first). Keep changes isolated until the user explicitly approves the
  diff and empirical proofs before merging (even under `--run`).
- **Concrete and falsifiable**: Ban fluff ("world-class", "much better"); use
  numbers (`10x`, `100x`, `50%`, `0`), universal scope (`every`, `all`), or
  formal criteria.

## Steps

Before the fenced prompt, answer four items concisely (**1–2 sentences each**;
do not repeat full prompt details already placed inside the fenced block):

1. **The tame ceiling**: What local-minimum tweak is the prompt settling for?
2. **The order-of-magnitude lever**: Pick the sharpest lever (or combine two)
   and state the exact target:
   - **10x-100x leap** — Push a measurable metric past what tuning can reach.
   - **Radical subtraction** — Cut 50%+ of code, config, steps, or (for
     proposals/decks) words/slides while preserving required behavior and data.
   - **Total systematization** — Turn an entire bug history (`git log`) or
     surface into permanent property tests, types, or automated checks.
   - **Exhaustive proof or counterexample** — Prove or fuzz implicit invariants
     (for docs/strategy: expose the sharpest logical holes cited to exact lines).
3. **The hard invariant**: What must stay strictly true (including Phase 1 tests
   only when core coverage is thin)?
4. **The proof bar & honest floor (`prove empirically`)**: Raw before/after
   metrics, `git diff --stat`, unchanged/higher test counts, or red-to-green
   logs, plus the **honest floor** proving any real physical/domain ceiling.

## Rewrite & Stop

Write the upgraded prompt in one fenced block with all 4 elements (target +
baseline, Pass/Fail bar, `be empirical` / `prove empirically` raw evidence, hard
invariant + honest floor + worktree isolation with pre-merge approval). Keep it
compact (1–2 paragraphs or 3–6 bullets, no multi-section headers or hype).

**Stop after the rewrite** and offer in one line to run it. Execute immediately
only if the user passed `--run` or asked to run right away (still stop before
merging isolated branches/worktrees).
