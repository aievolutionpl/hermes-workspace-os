---
name: workspace-handoff
description: "Close a session with the result, evidence, blockers and the single next action another agent can take. Use when stopping work, ending a day, or passing a task to someone else."
license: MIT
metadata:
  author: AI Evolution Polska and contributors
  source: https://github.com/aievolutionpl/agent-workspace
---

# Session handoff

The next agent reads `ACTIVE_CONTEXT.md` and nothing else first. Make that enough.

## Steps

1. Update the task once in `TASKS.md`: status, owner, evidence link, next action. Do not copy the task anywhere else.
2. Rewrite `ACTIVE_CONTEXT.md` (it is a snapshot, not a log) with [the handoff template](../../../templates/handoff.md):
   - current outcome and task ID;
   - what changed this session, with paths;
   - verified vs not verified;
   - blockers and who can unblock them;
   - exactly one next action, starting with a verb.
3. If a stable fact or decision appeared, route it through `workspace-memory`. Do not paste it into the handoff.
4. Add one entry to `memory/ACTIVITY.json` when the outcome is worth a weekly report.
5. Walk test: run `python3 tools/check.py` (every link and contract input must resolve), then open only `ACTIVE_CONTEXT.md` and its links. Could you state where things are, the task's status (from the `verify.md` verdict, not memory) and start the next action without the chat? If not, fix the gap.

## Anti-patterns

- A diary of everything tried. Keep the result and the lesson, drop the narrative.
- Three "next steps". Pick one; the rest live in the task.
- "Done" without an evidence path.
- Secrets, personal data or chat transcripts in the handoff.

## Pass / fail example

- Fail: "Worked on the site, mostly done, continue tomorrow."
- Pass: "SITE-4 hero built (`output/SITE-4/index.html`), mobile check passed (`evidence/SITE-4/verify.md`), CTA URL unconfirmed. Next: ask owner for booking URL."

When learning this workflow, read [the worked example](references/example.md).
