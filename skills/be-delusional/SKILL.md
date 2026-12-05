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
  behind characterization tests first.
---

# Be Delusional

Incremental prompts get incremental patches, and "minimal/quickest fix" asks
breed copy-pasted band-aids. Push the target by an order of magnitude on the
**same axis**—locked to an unbreakable invariant and an objective proof bar.

Calibrate ambition and tone to `@poteto`'s bar (scale examples, not fixed
quotas—size the target to the real headroom):
- "make this 100x faster"
- "delete half the codebase without breaking anything"
- "turn every bug we've ever fixed into a property test"
- "find all implicit invariants, formally prove them or find counterexamples"

## Input & Grounding

- Use whatever follows `/be-delusional`, or the most recent request in this
  conversation (if none, ask for the task in one line and stop).
- Inside a codebase, briefly inspect target files, benchmarks, git log, and test
  coverage first so baseline numbers, surfaces, and thin coverage are real.
- **Mirror input language**: match the user's language (for Traditional Chinese,
  use natural Taiwan phrasing while keeping exact English technical terms).

## Guardrails

- **Same axis, zero scope creep**: Escalate speed, simplicity, coverage, cost,
  or rigor—never bolt on unrelated features.
- **Extreme target + ironclad invariant**: Without a hard guardrail, extreme
  targets invite vandalism; with one, they force algorithmic or structural wins.
- **Empirical proof, zero reward hacking (`be empirical`)**: Forbid deleting,
  skipping, or weakening existing tests/assertions to manufacture a pass. Demand
  raw before/after numbers, test counts, and execution output—never verbal claims.
- **Reject band-aid framing**: Replace "smallest/fastest patch" thinking with
  root-cause elimination or structural simplification.
- **Thin-test gate & safe isolation**: On code with zero or thin tests, never
  cut 50%+ directly—stage Phase 1 (lock current behavior with characterization
  or golden tests) before Phase 2 (radical rewrite). Run large refactors in a
  dedicated branch or `git worktree` and merge only after proofs pass.
- **Concrete and falsifiable**: Ban fluff ("world-class", "much better"); use
  numbers (`10x`, `100x`, `50%`, `0`), universal scope (`every`, `all`), or formal criteria.

## Steps

Before rewriting, answer four items concisely:

1. **The tame ceiling**: What modest, local-minimum tweak is the current prompt
   implicitly settling for?
2. **The order-of-magnitude lever**: Pick the sharpest mode (or combine two) and
   state the exact target:
   - **10x-100x leap** — Push a measurable metric (latency, throughput, memory,
     build/CI time, cost, bundle size, token usage) past what tuning can reach.
   - **Radical subtraction** — Delete 50%+ of code, config, dependencies, steps,
     or (for prose/proposals/decks) words and slides while preserving every
     required behavior, core claim, and data point.
   - **Total systematization** — Turn an entire bug history or surface (every
     past bug in git log, every endpoint, every flag) into permanent property
     tests, types, or automated checks.
   - **Exhaustive proof or counterexample** — Extract implicit invariants and
     formally prove them, fuzz them, or surface concrete counterexamples (for
     docs/strategy: expose the sharpest logical holes or objections, each cited
     to exact source lines/paragraphs).
3. **The hard invariant**: What must stay strictly true so the agent cannot
   cheat by dropping edge cases, breaking callers, or deleting/weakening tests?
   (If test coverage is thin, lock Phase 1 characterization tests into this bar.)
4. **The proof bar & honest floor (`prove empirically`)**: What objective
   measurement, before/after diff stat, raw test output (unchanged or higher
   test count), or red-to-green reproduction proves success? State the **honest
   floor** (evidence of a real physical/algorithmic ceiling) so the agent stops
   honestly instead of faking it.

## Rewrite & Stop

Write the upgraded prompt in a single fenced block hitting all 4 hard elements
(concrete target + baseline, verifiable Pass/Fail bar, `be empirical` / `prove
empirically` raw evidence, hard invariant + honest floor + branch/worktree
isolation for large rewrites). Keep it compact—1-2 dense paragraphs or 3-6 crisp
bullets, no multi-section headers; cut polite hedging and corporate filler so
the prompt itself feels a little delusional.

**Stop after the rewrite** and offer in one line to run it. Only execute
immediately if the user explicitly passed `--run` or asked to run right away.
