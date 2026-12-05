---
name: workspace-backlog-triage
description: "Order existing tasks by deadline, impact and dependencies. Use when choosing the next item from a backlog, preparing weekly priorities, or deciding what to defer."
license: MIT
metadata:
  author: AI Evolution Polska and contributors
  source: https://github.com/aievolutionpl/agent-workspace
---

# Choose the next work from a backlog

Read the canonical board and the planning horizon. Keep the existing task IDs and links. If another tracker owns the work, use its records as the source for this review.

1. Identify outcomes with a dated commitment, items that unblock other work, and items waiting on a decision. Confirm dates, owners and dependencies from the records. Flag missing information where it would change the order.
2. Select work that fits the available capacity. Use a short rationale for the order. Keep blocked items visible with the action that would unblock them. When capacity is unknown, make the first executable item clear and treat the rest of the sequence as provisional.
3. Return a compact **now / next / deferred** view with task IDs, owner if known, next action, and a way to recognise completion. For a request to update the board, edit the existing rows by ID and preserve unrelated entries. For a prioritization request alone, return the proposed order.

Check that every selected task exists, its dependencies are satisfied or visible, and the proposed start fits the stated capacity. A newly ranked item retains its current delivery status.

See the [worked example](references/example.md) for a fictional decision and its evidence.
