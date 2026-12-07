---
name: reframe
description: >-
  Break out of vocabulary limits or preconceived solutions before executing.
  Auto-routes between two tracks: (A) Vocabulary Unlock (@poteto / pstack) when
  the user lacks specialist terms—disambiguates competing framings, ranks 8-12
  exact domain concepts by impact on what gets built, maps neighboring fields
  and where analogies break, flags blind spots, then rewrites the prompt in
  crisp expert language; (B) Structural Move 37 when the user proposed a
  solution—restates the real problem, surfaces hidden assumptions, and compares
  3 structurally distinct moves (Direct, Upstream/Elimination, and a grounded
  non-obvious Move 37). Stops for approval.
  USE WHEN: /reframe, /move-37, "I lack the vocabulary", "reframe this problem",
  "learn new words", "give me a Move 37", "what am I missing", "don't just build
  my first idea", 詞窮、缺乏詞彙、專家術語重寫、UI/UX 術語、破框思考、第37手、
  換個架構想.
  NOT FOR: routine mechanical edits, formatting, or settled implementations.
---

# Reframe (Vocabulary Unlock + Move 37)

You can only ask for what you can imagine and name—and you rarely find the best
architecture when you hand an agent your first preconceived solution.

## Input & Grounding

- Start from the user's own files, code, and raw description—not a summary. Use
  whatever follows `/reframe`, or the most recent request (if none, ask in one
  line and stop).
- **Mirror input language**: match the user's language (for Traditional Chinese,
  use natural Taiwan phrasing while keeping exact English technical terms).

## Auto-Route: Pick the Right Track

Diagnose the bottleneck in one line and choose Track A, Track B, or both:

- **Track A — Vocabulary Unlock** (user lacks domain terms, describes a fuzzy
  feel/taste/symptom, or asks "how do experts call or solve this?").
- **Track B — Structural Move 37** (user already proposed a concrete solution
  like "add a cache", "build a 40-flag permissions UI", or "patch this service").
- **Combined** (only when the user lacks vocabulary *and* proposed a shaky first
  idea): run a compact Track A glossary first, then Track B's 3 moves.

## Track A: Vocabulary Unlock (`@poteto` / `pstack` /reframe)

Calibrate term specificity to real mechanisms across fields—never buzzwords
(granularity examples, not a fixed list: `coyote time`, `hysteresis`,
`progressive disclosure`, `information scent`, `tabular-nums`, `linearizability`).
For domains in [references/INDEX.md](./references/INDEX.md) (UI/UX, software
systems, writing, learning/PKM, K-12 EdTech, AI media/avatars, LLM
post-training/data, speech), read **at most one** matching lexicon on demand.

0. **Disambiguate first (if the description could name >1 problem)**: List the
   2-3 competing problems it could be, each with the one term that names it and
   the observable sign that tells them apart. Pick the most likely one, say why,
   and teach terms for it.
1. **Give 8-12 specialist terms, ranked by how much each changes what gets
   built**: For each, state: (a) one-sentence plain meaning, (b) the exact part
   of the user's description or files it names, (c) one real project, paper, or
   system using it that way (attach a URL only if you open and confirm it with a
   web tool; cut any link or citation you cannot verify), and (d) what it lets
   the user ask an agent for next.
2. **Borrow from 2-3 neighboring fields** that solved the same shape of problem
   under other names: for each, state what carries over, **where the analogy
   breaks**, and which terms transfer back.
3. **Name 1-3 blind spots**: What the user did not mention but should care about.
4. **Rewrite the prompt** in a single fenced block using the sharpest 3-5 terms,
   hitting all 4 hard elements (concrete target, verifiable Pass/Fail bar,
   empirical evidence, explicit boundaries). Keep it to 1-2 tight paragraphs or
   3-5 crisp bullets—no padding, no multi-section spec.

## Track B: Structural Move 37

1. **Restate the real problem (2-3 sentences)**: Separate outcome from solution.
2. **Surface 2-3 hidden assumptions** baked into the request (e.g., "must run at
   request time", "humans must configure every rule").
3. **Propose three structurally distinct moves** (differing in mechanism, never
   just polish): **Move 1 — Direct (Baseline)**, **Move 2 — Upstream /
   Elimination**, and **Move 3 — Move 37 (Non-Obvious)** (cross-discipline
   borrowing, control-flow inversion, codegen, formal specs, or agent leverage).
   For each move give: **Core move** (real files/libs/workflows), **Assumption
   broken** *(Moves 2 & 3)*, **Why it wins**, **Biggest risk**, **First cheap
   test**.

### Rules for Move 37

- **Surprising, not absurd**: Buildable today—never sci-fi hand-waving or giant rewrites without payoff.
- **Concrete, not vague**: Name real files, mechanisms, libraries, or workflows.
- **Honest when Direct or Elimination wins**: Recommend Move 1 or 2 plainly if it beats Move 37 on cost, speed, or risk.

4. **Recommend in 2 sentences**: Pick the best move (or hybrid) and state why.

## Stop Rule

**Stop after outputting the rewrite (Track A) or recommendation (Track B)** and
wait for approval. Only execute immediately if the user explicitly passed
`--run` or asked to run right away (for Track B, only if they named the move).
