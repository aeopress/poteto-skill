---
name: sharpen
description: >-
  Rewrite a task into a deeper expert version of itself—never a bigger one.
  Before rewriting, identifies the exact field, what a top practitioner would do
  that the user did not ask for, the rawest primary source material instead of
  summaries, the named methods and tools to apply, and an external Pass/Fail
  verification check independent of the user or model. Then outputs a crisp
  4-element prompt and stops for approval.
  USE WHEN: /sharpen, /be-ambitious, "sharpen this prompt", "be ambitious",
  "make this deeper not bigger", "what would a top expert do", 任務變深、
  不要攤大、專家視角重寫、一手材料、深化提示詞.
  NOT FOR: expanding scope, adding new features, or cosmetic tone/length edits.
---

# Sharpen (Deeper, Not Bigger)

Raise the rigor of a task without inflating its scope. Depth comes from better
primary sources, named specialist methods, and external verification—never from
tacking on extra deliverables.

## Input & Grounding

- Use whatever follows `/sharpen`, or the most recent request in this
  conversation (if none, ask for the task in one line and stop).
- Inside a codebase or workspace, briefly inspect actual files/logs first so
  sources and commands are grounded in reality.
- **Mirror input language**: match the user's language (for Traditional Chinese,
  use natural Taiwan phrasing while keeping exact English technical terms).

## Rule: Deeper, Not Bigger

Keep the user's exact goal and scope. Drop any suggestion that turns the job
into a larger project or adds side quests. If you do not know a field's real
sources or tools well enough, say so honestly instead of inventing names.

## Steps

Name the **specific domain/discipline** first (e.g., "investigative journalism",
"public policy analysis", "SRE latency diagnosis", "clinical pharmacology"),
then answer four concrete questions:

1. **What a top professional would do that was not asked for**: The 2-3 moves
   that separate expert work from competent work (e.g., stating the decision
   served, checking base rates, reproducing before patching, testing the
   strongest counter-hypothesis).
2. **The rawest primary material**: The undigested sources an expert starts from
   instead of summaries—the raw dataset or statutory filing, not the chart or
   press release; the flamegraph/logs/code, not the ticket summary; the paper's
   methods & appendix, not the abstract. Name exact paths or locations when
   known.
3. **Specific methods and tools**: Named techniques, profilers, libraries,
   statistical tests, commands, or frameworks, and why each fits this task.
4. **External Pass/Fail proof**: What—other than the user or the model—proves
   the result is right (benchmark, reproduction, ground-truth dataset, test
   suite, real user measurement, domain rubric). State explicit pass and fail
   criteria.

## Rewrite & Stop

Write the sharpened prompt in a single fenced block covering all 4 elements
(concrete target from raw primary sources, named methods/tools, external
Pass/Fail check with required evidence, explicit scope boundary). Keep it
compact—1-2 tight paragraphs or 4-6 bullets with no multi-section spec headers.
Match the domain's natural idiom and the user's voice—avoid forcing
software-engineering jargon onto policy, research, or writing tasks.

**Stop after the rewrite** and offer in one line to run it. Only execute
immediately if the user explicitly passed `--run` or asked to run right away.
