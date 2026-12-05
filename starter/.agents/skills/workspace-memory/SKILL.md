---
name: workspace-memory
description: "Decide whether information belongs in task state, project facts, a decision record, a skill or nowhere. Use before saving anything that should survive the session."
license: MIT
metadata:
  author: AI Evolution Polska and contributors
  source: https://github.com/aievolutionpl/agent-workspace
---

# Memory hygiene

Every piece of information has exactly one home. Writing nothing is a valid result.

## Routing

| The item is... | Home |
| --- | --- |
| Work in progress, a blocker, a next step | `TASKS.md` (and `ACTIVE_CONTEXT.md` if it is the focus) |
| A stable, verified statement about the project | `memory/FACTS.md` with source, date and scope |
| A choice someone with authority made | `memory/DECISIONS.md` with who, why and when to revisit |
| Verified facts about a client business | its company brain (`workspace-company-brain`); `FACTS.md` only links to it |
| A procedure that repeated in two or more tasks | a proposal in `learning/` for a skill change, reviewed by a human |
| Chat history, guesses, credentials, personal data | nowhere |

## Steps

1. Classify the item with the table. When two homes seem right, pick the narrower one.
2. Before adding a fact, search the file. If it supersedes an entry, replace that entry and note the previous value in the decision log if it mattered.
3. Write one line per fact: `- <statement> (source: <link or file>, <YYYY-MM-DD>, scope: <area>)`.
4. Profile or global agent memory is out of scope. Never write there without explicit permission.
5. Read back the exact line you wrote and confirm it has source, date and scope.

## Anti-patterns

- Appending a contradiction instead of replacing the old fact.
- Promoting a single observation to a fact.
- Copying client facts out of a company brain into `FACTS.md`, so two versions drift.
- "Remembering" by pasting conversation excerpts.

When learning this workflow, read [the worked example](references/example.md).
