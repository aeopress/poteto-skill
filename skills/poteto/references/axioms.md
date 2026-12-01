# Poteto Core Axioms

Distilled principles from Lauren Tan (`@poteto`) applied across every mode in
`poteto-skill`.

## 1. The 4-Element Crisp Prompt

Strong prompts do not micromanage step-by-step instructions. Keep prompts short
and make sure every rewritten prompt specifies four hard elements:

1. **Concrete target**: What changes vs. what stays the same (exact module, flow,
   or metric).
2. **Verifiable Pass/Fail bar**: Objective acceptance criteria—never vague wishes
   like "make it cleaner" or "better UX."
3. **Empirical evidence (`be empirical` / `prove empirically`)**: Real proof
   the agent must present—before/after line counts or benchmark numbers, raw
   test output with test integrity intact (never deleting, skipping, or
   weakening assertions to force a pass), red-to-green fail-then-pass logs for
   bug/invariant work, screenshots, or exact source citations for prose. "It
   compiles" or verbal claims do not count as proof.
4. **Explicit boundary / invariant**: What must not be touched or broken (e.g.,
   "read-only first", "zero behavior regressions", "preserve public API").

## 2. Quick Fixes Considered Harmful

Asking an agent for "the smallest or fastest change" often degrades a codebase
faster than doing nothing. Future agent turns treat existing code as pattern
authority and replicate every shortcut or hack. When rewriting a fix request,
frame it around removing the root cause and leaving clean, idiomatic structure.

## 3. Codebase Is Memory & Trust Leverage Pyramid

Prose rules in `AGENTS.md`, `CLAUDE.md`, or comments are the weakest guardrail
because models still slip past them under context pressure. Enforce recurring
constraints as high up this pyramid as possible:

1. **Architecture & strong types** — Make invalid states unrepresentable.
2. **Static analysis, custom lint rules, CI gates, property tests, formal specs**
   — Catch violations automatically with zero human vigilance.
3. **Prompt / Skill prose rules** — Useful for workflow preferences and taste,
   not hard safety invariants.
4. **Human line-by-line review** — Lowest leverage; reserve for taste, judgment,
   and final trade-offs.

**Rule of Two**: Start lean ("start with nothing"). Observe real failure modes
before writing rules. Once the same mistake has been corrected twice, upgrade it
from prose into code, types, lint, or a test—or save a short skill if it is a
reusable workflow prompt.

## 4. Shorter Instructions for Stronger Models

A skill is simply a saved prompt. As models improve, strip defensive boilerplate
and keep only sharp mental models, workflow gates, and objective verification
bars. Treat every high-leverage dialogue as cognitive compounding: extract newly
learned domain vocabulary and invariants back into your next prompt or codebase.
