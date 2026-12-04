---
name: workspace-continuity
description: "Carry the minimum verified context into the next session without copying conversation history."
license: MIT
metadata:
  author: Agent Workspace contributors
  source: https://github.com/aievolutionpl/agent-workspace
---

# Cross-session continuity

**Inputs:** The project task ID, current evidence, decision owners and approved sharing scope.

Read current context before the task board. Reconcile status against evidence. Put the next action in the context, the state in the board, stable sourced facts in Facts and reasoning in Decisions. Record an unresolved conflict as open. At handoff, leave a small handoff packet with links instead of copying all notes. Archive superseded entries only with project-owner approval.

**Pre-flight:** A fresh session can name the owner, next action and evidence without seeing old conversations. No secrets, transcripts or other project memory appear in the handoff.

Read the [worked example](references/example.md) before the first run.
