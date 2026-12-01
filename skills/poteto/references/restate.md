# Mode: Restate (Plain-Language Alignment)

Catch misunderstandings in one message before writing code or running tools.

## When to Use

- The user just gave a long context dump, voice transcript, or multi-part workflow.
- Requirements feel ambiguous, high-stakes, or easy to misread.
- Triggered via `/poteto restate`, "restate my goal", 「先用白話複述」.

## Steps

1. **Do not jump to solutions or edits.** Inspect only what is strictly needed to
   understand references the user named.
2. **Restate in plain language** (concise, zero jargon padding):
   - **Your real goal**: What outcome you actually want to achieve.
   - **The problem you are solving**: What is broken, slow, or missing today.
   - **The proposed workflow / boundaries**: How you expect this to work, what is
     out of scope, and what "done" looks like.
3. **Flag 1-3 potential blind spots or ambiguities** as concrete questions (only
   real gaps, never invented pedantry).
4. **Stop and ask for confirmation.** Never start executing until the user
   corrects or confirms the restatement (even if `--run` was mentioned).
