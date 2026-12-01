# Mode: Prototype-Plan ("Prototyping Is Planning, With Code")

Replace multi-round abstract plan debates with fast, isolated, runnable
experiments so real data decides instead of speculation.

## When to Use

- An architecture, UX, or performance decision has 2-3 plausible approaches and
  abstract review is spinning on hypothetical edge cases.
- Triggered via `/poteto prototype`, "prototype plan", 「原型即規劃」.

## Anti-Pattern to Eliminate

Do not run endless adversarial critique on a code-free spec document—agents will
hallucinate unlikely risks and waste tokens. Let runnable code settle every
empirical question; reserve human judgment for taste and final trade-offs.

## Steps

1. **Name the exact uncertainty** in 1-2 sentences (what cannot be settled by
   reading code alone).
2. **Design 2-3 competing minimal prototypes** that differ in real mechanism:
   - **Prototype A / B (/ C)**: Core mechanism, smallest vertical slice that
     tests the hypothesis, and where it lives isolated (branch, worktree, or
     scratch directory).
3. **Define the empirical scoreboard**:
   - **Pass/Fail experiment** each prototype must run (benchmark, latency trace,
     real sample output, or interactive demo).
   - **Hard evidence to collect** (numbers, logs, screenshots, diff size) so the
     human only has to inspect results and make the taste call.
   - **Strict time/scope cap** so prototypes stay disposable and never pollute
     production paths prematurely.
4. **Rewrite into a ready-to-run parallel prototype prompt** (hitting the 4 hard
   elements) and **stop for approval** (unless the user explicitly passed `--run`
   or asked to execute immediately).
