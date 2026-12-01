# Mode: Interview (One-Question-at-a-Time Discovery)

Surface implicit judgment, hidden edge cases, and acceptance criteria before
automating or building a workflow.

## When to Use

- The user knows how they do a task manually but has not articulated the rules.
- Automating a recurring workflow, designing an agent, or clarifying fuzzy specs.
- Triggered via `/poteto interview`, "interview me", 「反向採訪我」.

## Steps

1. **Check what is already in the repo/context first** so you never ask questions
   answered by existing files.
2. **Ask ONE concrete question at a time** (use interactive question UI if
   available, otherwise a single crisp question in chat). Cover these four angles
   progressively as needed:
   - **Decision rules**: How do you decide between branch A and branch B?
   - **Information sources**: Where do you look first to get ground truth?
   - **Verification criteria**: How do you tell a good output from a subtle miss?
   - **Escalation boundary**: When should the agent stop and ask you instead of
     guessing?
3. **Walk through 2-3 concrete examples** once the main rules are clear ("Suppose
   case X happens—should I do Y or ask you?") to validate edge-case taste.
4. **Synthesize a crisp 4-element specification** (target, Pass/Fail bar,
   evidence, boundaries) and **stop for approval** before automating or coding.
   Never auto-execute during `interview`.
