# Mode: Audit Stage 2 — Blinded Ablation Eval

Empirically prove which surviving agent-facing instructions, skills, and spec
docs earn their context window—and cut everything that hurts or fails to beat a
pre-registered bar (distilled from `@poteto`'s ablation workflow).

Load this file **only** when `/poteto audit --ablate` is invoked or the user
approves testing surviving candidates after Stage 1 ([audit.md](./audit.md)).

## Prerequisites

- **Prune and enforce first**: Do not waste ablation runs testing prose that
  restates code/types or belongs in a linter, compiler check, typed API, or CI
  test. Apply or isolate Stage 1 deletions and code/lint promotions before
  measuring remaining prose.
- **Keep product docs out of scope**: Distinguish internal agent-facing
  instructions/specs from human-facing product docs (`README`, user guides,
  published skill deliverables) so ablation never recommends deleting the
  product itself.

## Step 1: Design & Pre-Register the Protocol (Gate 1 — Stop)

Before launching any replicate runs, write the experiment plan and stop for user
approval:

1. **Pick 1–2 representative real tasks** from the repository with an objective
   rubric and automated probe/stress tests.
2. **Pre-register the prune rule before running** (for example: "drop the larger
   text set unless its median beats the smaller set by at least 2 points" or an
   equivalent objective threshold). Never relax the rule after seeing scores.
3. **Define three conditions on clean commits or isolated `git worktree`s** that
   differ **ONLY** in the text under test:
   - **A**: Full current instructions, skills, and agent-facing docs.
   - **B**: Domain-only instructions (generic boilerplate and unrelated docs
     removed).
   - **C**: Minimal root instructions only (`0` skills and `0` extra docs).
4. **Replicates & cost estimate**: Specify **3 fresh isolated replicates per
   condition** (`9` runs for 1 task, `18` for 2 tasks), each starting with a
   clean context, plus estimated wall-clock time and token/judge cost.
5. **Hard Stop (Gate 1)**: Do not run replicates until the user approves the
   tasks, pre-registered prune rule, conditions, and budget (even if `--run` was
   passed).

## Step 2: Execute, Audit Transcripts & Grade Blind

After Gate 1 approval:

1. **Run 3 isolated replicates per condition** (`A`, `B`, `C`) on clean commits
   or worktrees with identical model settings and task prompts.
2. **Audit transcripts for leaks and dead weight**:
   - Record which docs/skills were actually opened during each run vs. merely
     loaded passively in the system prompt.
   - Flag every doc/skill that was **never opened** across all replicates.
   - Flag any cross-condition leak or accidental reference to condition labels.
3. **Grade blind**:
   - Strip branch names, commit SHAs, timestamps, and notes from every diff and
     built artifact before scoring.
   - Run automated probe/stress tests on each blinded output.
   - Use a **separate judge model** (with no condition labels) plus automated
     probe results to score each blinded diff and built artifact against the
     pre-registered rubric.

## Step 3: Scorecard, Prune Plan & Final Stop (Gate 2)

Deliver a four-part empirical report:

1. **Ablation Scorecard**: Per-condition (`A`, `B`, `C`) median, min/max across
   the 3 replicates, automated probe pass rates, and explicit Pass/Fail verdict
   against the pre-registered prune rule.
2. **Open-Rate & Impact Analysis**: Which docs/skills were never opened, and
   exact examples (with artifact/diff citations) where extra text **hurt** or
   **helped** performance.
3. **Prune & Code-Promotion Plan**:
   - Exact files or sections failing the pre-registered prune rule (candidates
     for deletion).
   - Every recurring failure mode observed across replicates mapped to a new
     **test, type, or linter rule**—never new prose.
4. **Hard Stop (Gate 2)**: Delete nothing automatically. Ask the user to approve
   which failed text sets to delete and which tests/lints to add, then apply
   only approved items.
