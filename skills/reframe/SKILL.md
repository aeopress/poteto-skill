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
  USE WHEN: /reframe, "Move 37", "I lack the vocabulary", "reframe this problem",
  "learn new words", "give me a Move 37", "what am I missing", "don't just build
  my first idea", 詞窮、缺乏詞彙、專家術語重寫、UI/UX 術語、破框思考、第37手、
  換個架構想.
  NOT FOR: routine mechanical edits, formatting, or settled implementations.
---

# Reframe (Vocabulary Unlock + Move 37)

## Input & Grounding

- Start from the user's own files, code, and raw description—not a summary. Use
  whatever follows `/reframe`, or the most recent request (if none, ask in one
  line and stop).
- **Evidence & baseline fidelity**: Strictly distinguish directly observed or
  measured values in user files from inferred estimates; never state unmeasured
  parameters as established facts.
- **Mirror input language**: match the user's language (for Traditional Chinese,
  use natural Taiwan phrasing while keeping exact English technical terms).

## Auto-Route: Pick the Right Track

Diagnose the bottleneck in one line and choose Track A, Track B, or Combined:

- **Track A — Vocabulary Unlock**: user lacks domain terms, describes a fuzzy
  feel/taste/symptom, or asks how experts name or solve it.
- **Track B — Structural Move 37**: user already proposed a concrete solution
  (e.g., "add a cache", "build a 40-flag UI", "patch this service").
- **Combined** (lacks vocabulary *and* proposed a shaky first idea): run a
  compact Track A glossary first, then Track B's 3 moves.

## Track A: Vocabulary Unlock (`@poteto` / `pstack` /reframe)

Name real mechanisms across fields—never buzzwords. For domains in
[references/INDEX.md](./references/INDEX.md) (UI/UX, software systems, writing,
learning/PKM, K-12 EdTech, AI media/avatars, LLM post-training/data, speech),
read **1** matching lexicon on demand—or up to **2** only when the symptom
clearly spans two listed domains (e.g., K-12 pedagogy + touch UI, or avatar
lip-sync + speech alignment). Read **none** outside these 8 domains.

0. **Disambiguate first (if the description could name >1 problem)**: List the
   2–3 competing problems with each canonical term and observable sign that
   tells them apart; pick the most likely one, explain why, and proceed.
1. **Give 8–12 specialist terms, ranked by impact on what gets built**: For each
   term, state: (a) one-sentence plain meaning, (b) the exact part of the user's
   description or files it names, (c) one verified standard, browser/OS API,
   open-source system, or user-repo surface using it—**evidence beats quota**:
   attach a URL only if opened and confirmed via a web tool in this turn; if
   offline or uncertain of exact attribution, cite canonical specs/APIs or omit
   the external system name rather than guessing, and (d) what it lets the user
   ask an agent for next.
2. **Borrow from 2–3 neighboring fields** solving the same problem shape under
   other names: state what carries over, **where the analogy breaks**, and which
   terms transfer back.
3. **Name 1–3 blind spots**: What the user missed but should care about (**one
   independent risk per item**—never bundle multiple unrelated risks into one).
4. **Rewrite the prompt** in a single fenced block using the sharpest mechanism
   terms for each core symptom (typically 3–5 terms for a single-symptom ask;
   cover every distinct symptom cleanly without dropping needed terms on
   multi-symptom asks), hitting all 4 hard elements (concrete target, verifiable
   Pass/Fail bar, empirical evidence, explicit boundaries) without multi-section
   padding.

## Track B: Structural Move 37

1. **Restate the real problem**: Separate desired outcome from proposed solution.
2. **Surface 2–3 hidden assumptions** baked into the request.
3. **Compare three structurally distinct moves** (differing in mechanism, never
   sci-fi hand-waving): **Move 1 — Direct (Baseline)**, **Move 2 — Upstream /
   Elimination**, and **Move 3 — Move 37 (Non-Obvious)** (cross-discipline
   borrowing, control-flow inversion, codegen, formal specs, or agent leverage).
   For each move give: **Core move** (real files/libs/mechanisms), **Assumption
   broken** *(Moves 2 & 3)*, **Why it wins**, **Biggest risk**, **First cheap
   test**.
4. **Recommend honestly**: Pick the best move (or hybrid) and state why—pick
   Move 1 or 2 plainly whenever it beats Move 37 on cost, speed, or risk.

## Stop Rule

**Stop after outputting the rewrite (Track A) or recommendation (Track B)** and
wait for approval. Execute immediately only if the user explicitly passed
`--run` or asked to run right away (for Track B, only if they named the move).
