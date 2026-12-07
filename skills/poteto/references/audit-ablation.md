# Mode: Audit Stage 2 — Blinded Ablation Eval

Empirically prove which surviving agent-facing rules, skills, and specs earn
their context window—and cut what hurts or fails a pre-registered bar
(distilled from `@poteto`'s ablation workflow; runs after [audit.md](./audit.md)).

## Step 1: Design & Pre-Register the Protocol (Gate 1 — Hard Stop)

Edit nothing, create no worktrees, and run no replicates until the user approves
this plan (even if `--run` was passed):

1. **Stage 1 prerequisite & scope boundary**: Plan to apply or isolate Stage 1
   dead-prose removals and lint/type promotions first so ablation never wastes
   tokens on mechanically enforceable rules. Keep human-facing product docs and
   published skill deliverables out of deletion scope.
2. **Domain-matched representative tasks (1–2+ real repo tasks)**: Every
   on-demand skill or doc slated for potential deletion must be paired with at
   least 1 real task inside its trigger domain, with an objective rubric and
   automated probe/stress tests. Never evaluate a domain skill solely on
   unrelated tasks.
3. **Pre-register the prune rule before running**: Lock both (a) a score bar
   (e.g., drop the larger text set unless its median beats the smaller set by
   `>= 2` points) and (b) a **zero regression gate on critical contract probes**
   (any failed contract probe blocks pruning regardless of raw median). Never
   relax thresholds after seeing scores.
4. **Three isolated conditions & Pre-Flight env isolation**: Run **3 fresh
   isolated replicates per condition** (`A`: full current rules/skills/docs;
   `B`: domain-only rules; `C`: minimal root instructions, `0` skills/extra
   docs) on clean commits/worktrees differing **only** in the text under test.
   Each condition must use an isolated `HOME` / skill-search directory so global
   `~/.gemini`, `~/.agents`, `~/.claude`, or `~/.codex` symlinks never leak into
   Condition `C`. Include a Pre-Flight manifest check—halt before billing if
   Condition `C` sees any skill under test.
5. **Budget estimate & Gate 1 Stop**: State exact run count, wall-clock time,
   and token/judge cost, then stop for approval.

## Step 2: Execute, Audit Four-State Exposure & Grade Blind

After Gate 1 approval:

1. **Run Pre-Flight, then 3 isolated replicates per condition** with identical
   model settings and task prompts; record visible skill manifests per group.
2. **Audit transcripts across four exposure states** for every candidate file:
   - `not_exposed` (absent from system prompt and search paths)
   - `exposed_metadata` (injected into system prompt or skill list without read)
   - `opened` (actively read via tool call)
   - `untriggered_by_task` (available on disk but outside this task's domain)
   Compute per-file open rates across replicates, flag every file never opened,
   and flag any cross-condition leak or accidental condition label.
3. **Grade blind**: Strip branch names, 7–40 char hex commit SHAs, paths,
   timestamps, and notes from every diff and built artifact. Run automated probe
   tests, then have a **separate judge model** score the anonymized outputs
   against the rubric (watch for verbosity bias; score conciseness/contract
   adherence strictly).

## Step 3: Scorecard, Prune Plan & Final Stop (Gate 2 — Hard Stop)

Deliver a four-part empirical report:

1. **Ablation Scorecard**: Per-condition (`A`, `B`, `C`) median, min/max,
   critical probe pass rates, and verdict against the pre-registered rule.
2. **Exposure & Impact Analysis**: Four-state open-rate table and concrete
   citations showing where extra text **helped** or **hurt**. Mark any
   `untriggered_by_task` candidate **inconclusive (do not delete)**; a grouped
   score drop only justifies deleting a specific file if that file's trigger
   domain was actually tested.
3. **Prune & Code-Promotion Plan**:
   - Exact files/sections failing the pre-registered bar on domain-matched tasks
     (candidates for removal).
   - **Mandatory code promotion**: Map every recurring failure mode observed
     across replicates to a concrete **test, type, linter, or validator rule**—
     never new prose.
4. **Gate 2 Hard Stop**: Delete or edit nothing automatically. Ask which
   removals and code/test promotions to apply, then execute only approved items.
