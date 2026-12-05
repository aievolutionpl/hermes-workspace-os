---
name: workspace-continuity
description: "Carry only verified context into the next session or agent without copying chat history. Use at the start of a new session, when switching agents, or when context feels stale."
license: MIT
metadata:
  author: AI Evolution Polska and contributors
  source: https://github.com/aievolutionpl/agent-workspace
---

# Cross-session continuity

**Inputs:** The project task ID, current evidence, decision owners and approved sharing scope.

Read current context before the task board. Reconcile status against evidence: status is what exists on disk, including line 1 of each `evidence/<task-id>/verify.md`; `python3 tools/check.py` lists them and any broken links. A project with a `CONTEXT.md` contract tells you exactly which inputs to load; load nothing else. Put the next action in the context, the state in the board, stable sourced facts in Facts and reasoning in Decisions. Record an unresolved conflict as open. At handoff, leave a small handoff packet with links instead of copying all notes. Archive superseded entries only with project-owner approval.

**Pre-flight:** A fresh session can name the owner, next action and evidence without seeing old conversations. No secrets, transcripts or other project memory appear in the handoff.

Read the [worked example](references/example.md) before the first run.
