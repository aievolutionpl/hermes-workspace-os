---
name: workspace-intake
description: "Turn a new request into one task with an agreed outcome, boundaries and testable acceptance criteria. Use when a brief is new, vague, or arrives without a definition of done."
license: MIT
metadata:
  author: AI Evolution Polska and contributors
  source: https://github.com/aievolutionpl/agent-workspace
---

# Task intake

A good task can be picked up and checked by someone who never saw the chat.

## Steps

1. Search `TASKS.md` for the same outcome. Update an existing task instead of creating a duplicate.
2. Write the task with [the task template](../../../templates/task.md):
   - **Outcome:** one sentence a reader can say yes or no to.
   - **Inputs:** files, links and people that may be used. Everything else is out of scope.
   - **Deliverable:** file type and path under `output/<task-id>/`.
   - **Acceptance criteria:** 2 to 5 observable checks.
   - **Approval needed:** any publish, send, spend, delete or account change.
   - **Next action:** one concrete step.
3. If the task is for a real business and `projects/<client>/brain/output/AGENT_CONTEXT.md` exists, link it under Inputs. If it does not and the work is branded, suggest `workspace-company-brain`.
4. If the work will repeat for the same project (a monthly report, a client's weekly posts), give the project a contract: copy [the contract template](../../../templates/CONTEXT.md) to `projects/<id>/CONTEXT.md` with exact input paths, a Do NOT load line and the check. Stable material (voice, rules, brand) goes in `projects/<id>/reference/`; each run's work goes in `output/<task-id>/`. One-off tasks don't need a contract.
5. Resolve cheap choices with a written assumption. Ask only when the answer changes scope, access, recipient or cost.
6. Reread the task as a stranger: can you tell what done looks like and how to check it?

## Acceptance criteria that work

- Weak: "Nice landing page." Strong: "Page loads on a 390 px viewport with no horizontal scroll; hero states the offer from the brief; CTA links to the booking URL."
- Weak: "Research competitors." Strong: "Table of 3 to 5 competitors, each claim with a source link and access date."

## Anti-patterns

- Several outcomes in one task. Split them.
- Criteria that only the author can judge ("looks good").
- Hidden external actions. Every publish, send or spend is listed under Approval needed.

For a first task, read [the worked example](references/example.md).
