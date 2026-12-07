# poteto-skill

English | [繁體中文 (台灣)](README.zh-TW.md) | [Usage Guide (ZH-TW)](docs/usage-guide.zh-TW.md) | [Interactive Playbook (`docs/index.html`)](https://aeopress.github.io/poteto-skill/)

![poteto-skill: Turn timid asks into verifiable 4-element prompts](assets/readme-hero.png)

`poteto-skill` is a cross-platform agent skill suite based on Lauren Tan's (`@poteto`) prompting principles and `DannyMac180/skills`. It works across Antigravity, Claude Code, Codex CLI, and `.agents`-compatible tools.

## Why this suite exists

Stronger models follow short, direct instructions better than long prompt templates. Instead of loading dozens of overlapping skills into every session, `poteto-skill` uses a hybrid layout:

* **1 router hub (`/poteto`)** that diagnoses the task bottleneck, picks one of 7 modes, and applies the shared prompting rules.
* **3 standalone shortcut skills (`/be-delusional`, `/sharpen`, `/reframe`)** for the three prompt rewrites used most often before starting work.

Every mode follows three defaults:

1. **Mirror input language**: Each `SKILL.md` is written in English with English and Traditional Chinese triggers. Analysis and rewritten prompts follow the language of your request.
2. **Stop before executing**: Rewrite and planning modes output their analysis and prompt, then wait for approval. Add `--run` (or tell the agent to execute immediately) to continue without pausing (`reframe` Track B still pauses until you pick a move, and large `be-delusional` worktree rewrites still pause before merging). `restate`, `interview`, and `audit` always stop for confirmation.
3. **Shared `@poteto` axioms**:
   * **4-element prompt**: concrete target, verifiable Pass/Fail criterion, empirical proof (`be empirical` / `prove empirically`), and explicit boundaries or invariants.
   * **Anti-reward-hacking**: forbid deleting, skipping, or weakening tests and assertions to report a pass. Require raw before/after metrics, unchanged or higher test counts, and red-to-green (fail-then-pass) logs for fixes.
   * **Quick fixes considered harmful**: avoid "minimal/quickest patch" prompts that leave temporary workarounds future agents repeat.
   * **Codebase is memory**: follow the trust-leverage pyramid (`Architecture & strong types > Static analysis / Lint / CI / formal checks > Prompt / Skill prose > Human line-by-line review`). After correcting the same agent mistake twice, move the rule into code, types, lint, or CI.

## Skills and modes

Need an interactive weapon picker across code, proposal, and research scenarios? Open the single-file interactive playbook at [docs/index.html](docs/index.html) locally or on [GitHub Pages](https://aeopress.github.io/poteto-skill/) (includes a ZH-TW / EN toggle, Before/After switcher, combo playbooks, and one-click template copy).

![poteto-skill decision map: pick the sharpest mode for your task](assets/decision-map.png)

| Command / Mode | Packaging | When to use | Core output |
| --- | --- | --- | --- |
| `/poteto` | Main hub skill | You are unsure which mode fits, or want to invoke any of the 7 modes | Diagnoses the bottleneck, routes to one mode, and applies shared axioms |
| `/be-delusional` | Standalone shortcut | The prompt is timid or incremental ("make it slightly faster/cleaner") | Tame ceiling, 10x-100x lever (leap, radical subtraction, systematization, proof/counterexample), hard invariant, empirical proof bar, and honest floor |
| `/sharpen` | Standalone shortcut | The prompt is shallow or generic and needs expert rigor without scope creep | Named domain, 2-3 top-practitioner moves, rawest primary source material, named methods and tools, and an external Pass/Fail check |
| `/reframe` | Standalone shortcut | You lack domain vocabulary or are locked into a preconceived solution | Auto-routes: Track A (disambiguates competing framings, ranks 8-12 specialist terms by impact with agent asks, analogy breaks, blind spots, and 8 on-demand domain lexicons via `references/INDEX.md`) or Track B (`Move 37`: real problem, hidden assumptions, and Direct vs. Upstream/Elimination vs. Move 37) |
| `/poteto restate` | Hub sub-mode | Long context dump, messy voice transcript, or high-stakes request | Plain-language restatement of goal, problem, workflow boundaries, and 1-3 ambiguities; always stops |
| `/poteto interview` | Hub sub-mode | Decision rules and taste are still implicit in your head | One question at a time (decisions, ground truth, verification, escalation), 2-3 worked examples, then a 4-element spec; always stops |
| `/poteto prototype` | Hub sub-mode | Abstract plan debates are spinning without code | 2-3 isolated minimal prototypes with a Pass/Fail empirical scoreboard |
| `/poteto audit` | Hub sub-mode | `AGENTS.md`, `CLAUDE.md`, `SKILL.md`, spec docs, or harness prompts feel bloated or unproven | Stage 1 read-only byte-size inventory, 3-bucket triage (restates code / mechanically enforceable / irreducible judgment), and `A1`-`A6` checks with `file:line` findings; optional Stage 2 `--ablate` blinded A/B/C ablation eval; always stops |
| `explain-this` *(optional)* | Opt-in standalone skill | You want to study a paper, PDF, article, code diff, or repo instead of reading a summary | Learner-profiled explanation (`~/.explain-this/LEARNER.md`), artifact-grounded comprehension quiz, and SM-2 spaced-repetition cards |

## Installation

### 1. Clone and install via symlinks (recommended)

`scripts/install.sh` links the 4 core skills (`poteto`, `be-delusional`, `sharpen`, `reframe`) into four global directories by default. Add `--with-explain-this` to also link the optional `explain-this` skill:

* `~/.gemini/config/skills` (Antigravity)
* `~/.agents/skills` (Shared agent standard)
* `~/.claude/skills` (Claude Code)
* `~/.codex/skills` (Codex CLI)

Clone into a directory you plan to keep, since `scripts/install.sh` creates symlinks pointing back to it.

```bash
git clone https://github.com/aeopress/poteto-skill.git
cd poteto-skill

# Validate frontmatter, relative links, and line-count budget
python3 scripts/validate.py

# Preview symlinks without modifying disk
./scripts/install.sh --dry-run

# Install symlinks to all 4 global skill directories (4 core skills)
./scripts/install.sh

# Optional: also install the companion explain-this skill
./scripts/install.sh --with-explain-this

# Inspect current installation status
./scripts/install.sh --status
```

### 2. Install to specific directories only

```bash
./scripts/install.sh --target ~/.gemini/config/skills --target ~/.claude/skills
```

### 3. Manual copy (without symlinks)

```bash
cp -R skills/poteto skills/be-delusional skills/sharpen skills/reframe ~/.claude/skills/
```

### 4. Uninstall

This command removes only symlinks pointing to this repository and leaves unrelated skills untouched:

```bash
./scripts/install.sh --uninstall
# Add --all to also remove the optional explain-this symlink:
./scripts/install.sh --uninstall --all
```

## Usage

Start a new session after installing, then invoke any shortcut directly or let `/poteto` choose the mode:

```text
/poteto <describe your task or paste context>
/be-delusional <timid task to push 10x-100x>
/sharpen <task to deepen without expanding scope>
/reframe <vague domain wish OR preconceived solution>
/poteto restate <long background or workflow>
/poteto interview <manual workflow you want to automate>
/poteto prototype <competing design options to test in code>
/poteto audit <optional repo path or instruction files to prune>
/poteto audit --ablate <optional scope for blinded A/B/C ablation eval>
```

Append `--run` (or explicitly say "execute right after rewriting") if you want the agent to proceed without pausing after the rewrite (`reframe` Track B still pauses unless you name the move; large `be-delusional` worktree rewrites still require sign-off before merging). `restate`, `interview`, and `audit` ignore `--run` and always wait for your reply.

## Use cases and examples

### Code and engineering scenarios

#### 1. Legacy module slimming (`/be-delusional`)

* **Before**: `Clean up the legacy billing module so it is easier to maintain.`
* **Invoke**: `/be-delusional Clean up the legacy billing module so it is easier to maintain.`
* **Result**: The rewrite escalates the goal to deleting 50%+ of lines and redundant abstractions in an isolated branch or `git worktree`. If test coverage is thin, it stages characterization tests first before deleting code, locks public interfaces and existing tests as a hard invariant (no deleted or skipped assertions), and requires raw `git diff --stat`, before/after line counts, and full test output (`be empirical`).

#### 2. CI and performance optimization (`/be-delusional`)

* **Before**: `Speed up our CI test suite; it takes about 12 minutes right now.`
* **Invoke**: `/be-delusional Speed up our CI test suite; it takes about 12 minutes right now.`
* **Result**: The skill sets a 10x target (under 75 seconds) instead of minor caching tweaks, locks test coverage and assertion count as the hard invariant, and requires before/after timing logs plus an honest ceiling proof if I/O or external APIs cap the gain.

#### 3. Recurring bug classes and implicit invariants (`/be-delusional`)

* **Before**: `Add a regression test for the race condition we just fixed in the queue worker.`
* **Invoke**: `/be-delusional Add a regression test for the race condition we just fixed in the queue worker.`
* **Result**: The rewrite instructs the agent to sweep `git log` for past queue bugs, turn them into property-based tests, extract implicit concurrency invariants, and provide red-to-green logs (run failing counterexamples first, then show them passing).

#### 4. Root-cause investigation (`/sharpen`)

* **Before**: `Find out why our checkout page got slower last week.`
* **Invoke**: `/sharpen Find out why our checkout page got slower last week.`
* **Result**: The skill names the discipline (Web Performance and SRE), starts from raw sources (HAR traces, server p95 logs, `git diff` across the regression window, and bundle analyzer output) instead of ticket summaries, names profiling tools, and requires reproducible before/after latency measurements.

#### 5. Challenging a first-draft architecture (`/reframe` Track B: Move 37)

* **Before**: `Add a Redis caching layer in front of our reporting queries because dashboards take 8 seconds.`
* **Invoke**: `/reframe Add a Redis caching layer in front of our reporting queries because dashboards take 8 seconds.`
* **Result**: The skill restates the actual goal (sub-second dashboard loads with fresh numbers), exposes hidden assumptions ("must compute at request time"), and compares three options with a 1-hour test for each:
  1. **Direct Move**: Tuned query indexes and a Redis TTL cache.
  2. **Upstream / Elimination Move**: Pre-aggregated materialized views or incremental rollups updated on write.
  3. **Move 37**: Embedded DuckDB or SQLite read snapshots synced to the edge or client so reads put zero load on the reporting database.

#### 6. Naming UI/UX feel and interaction bugs (`/reframe` Track A + on-demand lexicon)

* **Before**: `Our dropdown menu feels finicky, the live numbers jump around, and the page shifts when images load.`
* **Invoke**: `/reframe Our dropdown menu feels finicky, the live numbers jump around, and the page shifts when images load.`
* **Result**: Track A consults `skills/reframe/references/ui-ux-lexicon.md` on demand, disambiguates pointer vs. layout vs. typography issues, ranks exact terms by implementation impact (`Steering law` / `hover intent` / `hysteresis`, `tabular-nums`, `scroll anchoring`, `interruptible animation`), notes where game-feel analogies like `coyote time` break on utility menus, flags blind spots (`focus management`, `pointercancel`), and rewrites a verifiable 4-element frontend prompt.

#### 7. Replacing spec debates with code experiments (`/poteto prototype`)

* **Invoke**: `/poteto prototype Our search ranking team keeps arguing between BM25 + vector hybrid vs. LLM reranker.`
* **Result**: The skill designs 2-3 isolated minimal prototypes on a fixed evaluation query set with Pass/Fail latency and NDCG metrics, so measured numbers settle the decision instead of review threads.

#### 8. Auditing repo instructions, specs, and skill context value (`/poteto audit` / `--ablate`)

* **Invoke**: `/poteto audit Review AGENTS.md, CLAUDE.md, spec docs, and our local skills for stale rules.` (or append `--ablate` for Stage 2 empirical ablation).
* **Result**: Stage 1 inventories every agent-facing file with its byte size, sorts each claim into 3 buckets (restates code or types -> delete, mechanically enforceable -> move into lint/types/tests, irreducible judgment -> keep candidate), and runs six checks (`A1`-`A6`) with `file:line` citations before stopping without edits. Passing `--ablate` loads `skills/poteto/references/audit-ablation.md` on demand to design a pre-registered, blinded A/B/C ablation eval (3 isolated replicates per condition, transcript open-rate audit, and separate-judge scoring) with hard stops before spending tokens and before deleting anything.

### Non-code scenarios (writing, strategy, research, operations)

#### 9. Trimming a proposal and checking its logic (`/be-delusional`)

* **Before**: `Polish this Q3 product proposal so it sounds more convincing.`
* **Invoke**: `/be-delusional Polish this Q3 product proposal so it sounds more convincing.`
* **Result**: The rewrite calls for cutting word or slide count by 50% with zero dropped conclusions or data points, and listing 5 concrete logical flaws an executive reviewer could challenge, each cited to exact paragraphs in the draft (`prove empirically`).

#### 10. Primary-source literature or market research (`/sharpen`)

* **Before**: `Summarize the latest research on intermittent fasting.`
* **Invoke**: `/sharpen Summarize the latest research on intermittent fasting.`
* **Result**: The skill shifts the scope from blog summaries to raw primary material (randomized controlled trials, methods sections, attrition rates, effect sizes, and pre-registered endpoints) and defines external verification checks such as cross-checking sample sizes and funding disclosures.

#### 11. Working in an unfamiliar domain when you lack vocabulary (`/reframe` Track A: Vocabulary Unlock)

* **Before**: `I know nothing about music, but I want tense game background audio that does not feel noisy.`
* **Invoke**: `/reframe I know nothing about music, but I want tense game background audio that does not feel noisy.`
* **Result**: The skill disambiguates competing audio problems, ranks 8-12 specialist terms from game audio and film scoring (such as adaptive vertical remixing, ostinato, spectral masking, dynamic range compression, sparse low-mid arrangement, and diegetic cues) with plain definitions and agent asks, maps neighboring-field analogy breaks, and rewrites the prompt using the sharpest terms.

#### 12. Aligning on a messy brief (`/poteto restate`)

* **Invoke**: `/poteto restate` followed by a rough brain dump or voice transcript.
* **Result**: The skill restates your goal, underlying problem, boundaries, and 1-3 ambiguities in plain language, then waits for confirmation before drafting or executing.

#### 13. Automating a recurring manual routine (`/poteto interview`)

* **Invoke**: `/poteto interview Help me automate how I compile our Friday release digest.`
* **Result**: The skill asks one question at a time on decision rules, source-of-truth channels, quality checks, and escalation criteria, walks through 2-3 concrete examples, and produces a 4-element automation spec before writing scripts.

## Repository structure

```text
poteto-skill/
├── LICENSE
├── README.md
├── README.zh-TW.md
├── assets/
│   ├── decision-map.png
│   ├── decision-map-zh-tw.png
│   ├── readme-hero.png
│   └── social-preview.png
├── docs/
│   ├── index.html          # single-file bilingual interactive weapon picker
│   └── usage-guide.zh-TW.md # detailed usage guide (Traditional Chinese)
├── scripts/
│   ├── install.sh
│   └── validate.py
└── skills/
    ├── poteto/
    │   ├── SKILL.md
    │   └── references/
    │       ├── audit.md
    │       ├── audit-ablation.md
    │       ├── axioms.md
    │       ├── interview.md
    │       ├── prototype-plan.md
    │       └── restate.md
    ├── be-delusional/
    │   └── SKILL.md
    ├── sharpen/
    │   └── SKILL.md
    ├── reframe/
    │   ├── SKILL.md
    │   └── references/
    │       ├── INDEX.md
    │       ├── ui-ux-lexicon.md
    │       ├── swe-systems-lexicon.md
    │       ├── writing-lexicon.md
    │       ├── learning-pkm-lexicon.md
    │       ├── k12-edtech-lexicon.md
    │       ├── genai-media-avatar-lexicon.md
    │       ├── llm-posttrain-data-lexicon.md
    │       └── speech-audio-lexicon.md
    └── explain-this/       # optional companion skill (--with-explain-this)
        ├── LICENSE
        ├── SKILL.md
        ├── references/
        └── scripts/
```

## License

This repository is licensed under the [MIT License](LICENSE) (`Copyright (c) 2026 aeopress`). The optional `explain-this` skill retains its original upstream MIT notice in [skills/explain-this/LICENSE](skills/explain-this/LICENSE).

## Credits and sources

* Prompting and AI collaboration principles by Lauren Tan (`@poteto`), including Cursor `pstack`'s `/reframe` workflow.
* UI/UX interaction vocabulary list in `skills/reframe/references/ui-ux-lexicon.md` inspired by Lauren Tan (`@poteto`) and Jace (`@JaceSpidoodle`).
* Upstream skills and audit structure from `DannyMac180/skills` (MIT License, Copyright (c) 2026 Dan McAteer): `be-delusional`, `be-ambitious` (adapted from Felix Rieseberg), `move-37`, the read-only audit flow from `fable-5-2-prompt-audit`, and the optional `explain-this` skill.
