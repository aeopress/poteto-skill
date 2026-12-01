---
name: reframe
description: >-
  Break out of vocabulary limits or preconceived solutions before executing.
  Auto-routes between two tracks: (A) Vocabulary Unlock (@poteto) when the user
  lacks specialist terms—surfaces 8-12 exact domain concepts and adjacent-field
  mechanisms, then rewrites the prompt in crisp expert language; (B) Structural
  Move 37 when the user proposed a solution—restates the real problem, surfaces
  hidden assumptions, and compares 3 structurally distinct moves (Direct,
  Upstream/Elimination, and a grounded non-obvious Move 37). Stops for approval.
  USE WHEN: /reframe, /move-37, "I lack the vocabulary", "reframe this problem",
  "give me a Move 37", "what am I missing", "don't just build my first idea",
  詞窮、缺乏詞彙、專家術語重寫、破框思考、第37手、換個架構想.
  NOT FOR: routine mechanical edits, formatting, or settled implementations.
---

# Reframe (Vocabulary Unlock + Move 37)

You can only prompt what you can imagine and name—and you rarely find the best
architecture when you hand an agent your first preconceived solution.

## Input & Grounding

- Use whatever follows `/reframe`, or the most recent request in this
  conversation (if none, ask for the problem in one line and stop).
- Inside a codebase, briefly inspect relevant files first so every term and
  option is grounded in what actually exists.
- **Mirror input language**: match the user's language (for Traditional Chinese,
  use natural Taiwan phrasing while keeping exact English technical terms).

## Auto-Route: Pick the Right Track

Diagnose the bottleneck in one line and choose Track A, Track B, or both:

- **Track A — Vocabulary Unlock** (user says they lack terms, describes a fuzzy
  feel/taste in an unfamiliar domain, or asks "how do experts call/solve this?").
- **Track B — Structural Move 37** (user already suggested a concrete solution
  like "add a cache", "build a 40-flag permissions UI", or "patch this service").
- **Combined** (only when the user explicitly lacks domain vocabulary *and*
  proposed a shaky first idea): run a compact Track A glossary first, then
  Track B's 3 structural moves. Otherwise commit to one track.

## Track A: Vocabulary Unlock (`@poteto` /reframe)

1. **Name the target domain + 1-2 adjacent disciplines** that solved a
   structurally similar problem.
2. **Surface 8-12 precise specialist terms / mechanisms** (each with a one-line
   plain-language definition showing how it applies to the user's goal—no filler
   buzzwords).
3. **Rewrite the prompt** in a single fenced block using the sharpest 3-5 of
   those terms, hitting the 4 hard elements (concrete target, verifiable
   Pass/Fail bar, required evidence, explicit boundaries). Keep it to 1-2 tight
   paragraphs or 3-5 crisp bullets—never a multi-section spec.

## Track B: Structural Move 37

1. **Restate the real problem (2-3 sentences)**: Separate the underlying outcome
   from the proposed implementation.
2. **Surface 2-3 hidden assumptions**: Name the unspoken defaults baked into the
   request (e.g., "assumes this must run at request time", "assumes humans must
   configure every rule").
3. **Propose three structurally distinct moves** (differing in architecture or
   mechanism, never just polish):
   - **Move 1 — The Direct Move (Baseline)**: Cleanest, strongest conventional
     approach so novelty is earned.
   - **Move 2 — The Upstream / Elimination Move**: Dissolve the problem upstream,
     delete a layer, or remove the root condition.
   - **Move 3 — Move 37 (Non-Obvious Move)**: A genuinely surprising, structurally
     different mechanism (cross-discipline borrowing, control-flow inversion,
     codegen, formal specs, or agent-native leverage).

   For each move, give:
   - **Core move**: Concrete build/change (real files, libs, or workflows).
   - **Assumption broken** *(Moves 2 & 3)*: Which default it rejects.
   - **Why it wins**: Specific leverage over baseline.
   - **Biggest risk**: Sharpest failure mode.
   - **First cheap test**: One small check or prototype to validate it first.

### Rules for Move 37

- **Surprising, not absurd**: Legal, grounded, and buildable today—never sci-fi
  hand-waving, giant rewrites without payoff, or novelty for its own sake.
- **Concrete, not vague**: Name real files, mechanisms, libraries, or
  workflows—never generic advice like "use AI agents to rethink the workflow."
- **Honest when Direct or Elimination wins**: If Move 1 or Move 2 clearly beats
  Move 37 on cost, speed, or risk, recommend it plainly instead of forcing
  novelty.

4. **Recommend in 2 sentences**: Pick the best move (or hybrid) and state why
   plainly.

## Stop Rule

**Stop after outputting the rewrite (Track A) or recommendation (Track B)** and
wait for the user to confirm or choose a move. Only start executing immediately
if the user explicitly passed `--run` or asked to run right away (for Track B,
`--run` applies only if they already named which move to execute).
