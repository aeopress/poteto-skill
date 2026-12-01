# poteto-skill

English | [繁體中文 (台灣)](README.zh-TW.md)

A lightweight, cross-platform AI agent skill suite distilled from Lauren Tan's (`@poteto`) prompting principles and combined with `DannyMac180/skills` (`be-delusional`, `be-ambitious`, and `move-37`). Works across Antigravity, Claude Code, Codex CLI, and `.agents`-compatible tools.

## Why This Suite Exists

Stronger models reward shorter, higher-leverage instructions rather than bloated prompt templates. Instead of loading dozens of overlapping skills into every session, `poteto-skill` uses a **hybrid layout**:

* **1 router hub (`/poteto`)** that diagnoses the bottleneck, picks the sharpest mode from 6 workflows, and enforces shared prompting axioms.
* **3 standalone shortcut skills (`/be-delusional`, `/sharpen`, `/reframe`)** for the highest-frequency prompt transformations before starting hard work.

Every mode follows three defaults:

1. **Mirror input language**: `SKILL.md` instructions are written in concise English with bilingual triggers (English and Traditional Chinese), while analysis and rewritten prompts match the user's input language.
2. **Stop before executing**: Rewrite and planning modes output their analysis and prompt, then wait for approval. Pass `--run` (or explicitly instruct the agent to execute immediately) to continue right away. `restate` and `interview` always stop for confirmation.
3. **Shared `@poteto` axioms**:
   * **4-element prompt**: concrete target, verifiable Pass/Fail criterion, empirical proof (`be empirical` / `prove empirically`), and explicit boundaries or invariants.
   * **Anti-reward-hacking**: forbid deleting, skipping, or weakening tests and assertions to claim a win; demand raw before/after metrics, unchanged or higher test counts, and red-to-green (fail-then-pass) logs for fixes.
   * **Quick fixes considered harmful**: avoid "minimal/quickest patch" prompts that introduce band-aids future agents copy.
   * **Codebase is memory**: follow the trust-leverage pyramid (`Architecture & strong types > Static analysis / Lint / CI / formal checks > Prompt / Skill prose > Human line-by-line review`). After correcting the same agent mistake twice, move the rule into code, types, lint, or CI.

## Skills and Modes Overview

| Command / Mode | Packaging | When to Use | Core Output |
| --- | --- | --- | --- |
| `/poteto` | Main hub skill | Unsure which mode fits, or invoking any of the 6 modes | Diagnoses bottleneck, routes to one mode, enforces shared axioms |
| `/be-delusional` | Standalone shortcut | Prompt is timid or incremental ("make it slightly faster/cleaner") | Tame ceiling, 10x-100x lever (leap, radical subtraction, systematization, proof/counterexample), hard invariant, empirical proof bar + honest floor |
| `/sharpen` | Standalone shortcut | Prompt is shallow or generic; needs expert rigor without scope creep | Named domain, 2-3 top-practitioner moves, rawest primary source material, named methods/tools, external Pass/Fail check |
| `/reframe` | Standalone shortcut | Lacking domain vocabulary OR locked into a preconceived solution | Auto-routes: Track A (8-12 specialist terms + adjacent fields + rewritten prompt) or Track B (`Move 37`: real problem, hidden assumptions, Direct vs. Upstream/Elimination vs. Move 37) |
| `/poteto restate` | Hub sub-mode | Long context dump, messy voice transcript, or high-stakes request | Plain-language restatement of goal, problem, workflow boundaries, and 1-3 ambiguities; always stops |
| `/poteto interview` | Hub sub-mode | Decision rules and taste are still implicit in your head | One question at a time (decisions, ground truth, verification, escalation), 2-3 worked examples, then a 4-element spec; always stops |
| `/poteto prototype` | Hub sub-mode | Abstract plan debates are spinning without code | 2-3 minimal, isolated runnable prototypes with a Pass/Fail empirical scoreboard |

## Installation

### 1. Clone and Install via Symlinks (Recommended)

`scripts/install.sh` links all 4 skills (`poteto`, `be-delusional`, `sharpen`, `reframe`) into four global directories:

* `~/.gemini/config/skills` (Antigravity)
* `~/.agents/skills` (Shared agent standard)
* `~/.claude/skills` (Claude Code)
* `~/.codex/skills` (Codex CLI)

```bash
git clone https://github.com/aeopress/poteto-skill.git ~/zoo/skills/poteto-skill
cd ~/zoo/skills/poteto-skill

# Validate frontmatter, relative links, and line-count budget
python3 scripts/validate.py

# Preview symlinks without modifying disk
./scripts/install.sh --dry-run

# Install symlinks to all 4 global skill directories
./scripts/install.sh

# Inspect current installation status
./scripts/install.sh --status
```

### 2. Install to Specific Directories Only

```bash
./scripts/install.sh --target ~/.gemini/config/skills --target ~/.claude/skills
```

### 3. Manual Copy (Without Symlinks)

```bash
cp -R skills/poteto skills/be-delusional skills/sharpen skills/reframe ~/.claude/skills/
```

### 4. Uninstall

Removes only symlinks pointing to this repository and leaves unrelated skills untouched:

```bash
./scripts/install.sh --uninstall
```

## Usage Guide

Start a new session after installing, then invoke any shortcut directly or let `/poteto` choose the mode:

```text
/poteto <describe your task or paste context>
/be-delusional <timid task to push 10x-100x>
/sharpen <task to deepen without expanding scope>
/reframe <vague domain wish OR preconceived solution>
/poteto restate <long background or workflow>
/poteto interview <manual workflow you want to automate>
/poteto prototype <competing design options to test in code>
```

Append `--run` (or explicitly say "execute right after rewriting") if you want the agent to proceed without pausing after the rewrite. `restate` and `interview` ignore `--run` and always wait for your reply.

## Use Cases and Examples

### Code and Engineering Scenarios

#### 1. Legacy Module Slimming (`/be-delusional`)

* **Before**: `Clean up the legacy billing module so it is easier to maintain.`
* **Invoke**: `/be-delusional Clean up the legacy billing module so it is easier to maintain.`
* **What it produces**: Escalates to deleting 50%+ of lines and redundant abstractions under the hard invariant that all public interfaces and existing tests stay intact (no deleted or skipped assertions), requiring raw `git diff --stat`, before/after line counts, and full test output (`be empirical`).

#### 2. CI / Performance Optimization (`/be-delusional`)

* **Before**: `Speed up our CI test suite—it takes about 12 minutes right now.`
* **Invoke**: `/be-delusional Speed up our CI test suite—it takes about 12 minutes right now.`
* **What it produces**: Sets a 10x target (under 75 seconds) instead of minor caching tweaks, locks test coverage and assertion count as the hard invariant, and demands before/after timing logs plus an honest ceiling proof if I/O or external APIs cap the gain.

#### 3. Recurring Bug Class & Implicit Invariants (`/be-delusional`)

* **Before**: `Add a regression test for the race condition we just fixed in the queue worker.`
* **Invoke**: `/be-delusional Add a regression test for the race condition we just fixed in the queue worker.`
* **What it produces**: Sweeps `git log` for past queue bugs, turns them into property-based tests, extracts implicit concurrency invariants, and requires empirical red-to-green evidence (run failing counterexamples first, then show them passing).

#### 4. Deep Root-Cause Investigation (`/sharpen`)

* **Before**: `Find out why our checkout page got slower last week.`
* **Invoke**: `/sharpen Find out why our checkout page got slower last week.`
* **What it produces**: Names the discipline (Web Performance & SRE), starts from raw sources (HAR traces, server p95 logs, git diff across the regression window, bundle analyzer output) instead of ticket summaries, names profiling tools, and requires a reproducible before/after latency verification.

#### 5. Breaking Out of a First-Draft Architecture (`/reframe` Track B: Move 37)

* **Before**: `Add a Redis caching layer in front of our reporting queries because dashboards take 8 seconds.`
* **Invoke**: `/reframe Add a Redis caching layer in front of our reporting queries because dashboards take 8 seconds.`
* **What it produces**: Restates the actual goal (sub-second dashboard loads with fresh numbers), exposes hidden assumptions ("must compute at request time"), and compares:
  1. **Direct Move**: Tuned query indexes + Redis TTL cache.
  2. **Upstream / Elimination Move**: Pre-aggregated materialized views or incremental rollups updated on write.
  3. **Move 37**: Embedded DuckDB/SQLite read snapshots synced to edge/client with zero reporting-DB load at read time—plus a 1-hour cheap test for each.

#### 6. Replacing Spec Debates with Code Experiments (`/poteto prototype`)

* **Invoke**: `/poteto prototype Our search ranking team keeps arguing between BM25 + vector hybrid vs. LLM reranker.`
* **What it produces**: Designs 2-3 isolated minimal prototypes on a fixed evaluation query set with Pass/Fail latency and NDCG metrics so real numbers decide instead of abstract review threads.

### Non-Code Scenarios (Writing, Strategy, Research, Operations)

#### 7. Cutting Proposal Bloat and Stress-Testing Logic (`/be-delusional`)

* **Before**: `Polish this Q3 product proposal so it sounds more convincing.`
* **Invoke**: `/be-delusional Polish this Q3 product proposal so it sounds more convincing.`
* **What it produces**: Demands cutting word or slide count by 50% with zero dropped conclusions or data points, plus listing the 5 sharpest logical holes an executive reviewer would attack—each cited to exact paragraphs in the draft (`prove empirically`).

#### 8. Deep Literature or Market Research (`/sharpen`)

* **Before**: `Summarize the latest research on intermittent fasting.`
* **Invoke**: `/sharpen Summarize the latest research on intermittent fasting.`
* **What it produces**: Moves from blog summaries to raw primary material (randomized controlled trials, methods sections, attrition rates, effect sizes, pre-registered endpoints) and defines external verification criteria such as cross-checking sample sizes and funding disclosures.

#### 9. Crossing an Unfamiliar Domain When You Lack Vocabulary (`/reframe` Track A: Vocabulary Unlock)

* **Before**: `I know nothing about music, but I want tense game background audio that does not feel noisy.`
* **Invoke**: `/reframe I know nothing about music, but I want tense game background audio that does not feel noisy.`
* **What it produces**: Surfaces 8-12 precise terms from game audio and film scoring (such as adaptive vertical remixing, ostinato, spectral masking, dynamic range compression, sparse low-mid arrangement, diegetic cues) with plain definitions, then rewrites the prompt using the sharpest terms.

#### 10. Aligning on a Complex Messy Brief (`/poteto restate`)

* **Invoke**: `/poteto restate` followed by a rough brain dump or voice transcript.
* **What it produces**: Restates your real goal, underlying problem, boundaries, and 1-3 ambiguities in plain language and waits for confirmation before drafting or executing.

#### 11. Automating a Recurring Manual Routine (`/poteto interview`)

* **Invoke**: `/poteto interview Help me automate how I compile our Friday release digest.`
* **What it produces**: Interviews you one question at a time on decision rules, source-of-truth channels, quality checks, and escalation criteria, walks through 2-3 concrete examples, and produces a 4-element automation spec before writing scripts.

## Repository Structure

```text
poteto-skill/
├── README.md
├── README.zh-TW.md
├── scripts/
│   ├── install.sh
│   └── validate.py
└── skills/
    ├── poteto/
    │   ├── SKILL.md
    │   └── references/
    │       ├── axioms.md
    │       ├── interview.md
    │       ├── prototype-plan.md
    │       └── restate.md
    ├── be-delusional/
    │   └── SKILL.md
    ├── sharpen/
    │   └── SKILL.md
    └── reframe/
        └── SKILL.md
```

## Credits and Sources

* Prompting and AI collaboration principles by Lauren Tan (`@poteto`).
* Structural inspiration from `DannyMac180/skills` (MIT License): `be-delusional`, `be-ambitious` (adapted from Felix Rieseberg), and `move-37`.
