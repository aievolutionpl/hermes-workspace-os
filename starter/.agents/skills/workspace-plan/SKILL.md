---
name: workspace-plan
description: "Turn a bounded request into ordered checkpoints with dependencies and acceptance checks. Use when a task has several dependent steps or more than one deliverable."
license: MIT
metadata:
  author: AI Evolution Polska and contributors
  source: https://github.com/aievolutionpl/agent-workspace
---

# Project planning

1. Preflight: locate the canonical task and read the request, approved inputs, constraints and existing work. If the outcome or authority is unclear, state the gap before planning.
2. Define the deliverable and observable acceptance criteria; identify what is out of scope. Split work into ordered, independently checkable steps and record dependencies and ownership.
3. For each step specify inputs, output, verification and risks. Mark decisions or external actions requiring approval; distinguish assumptions from facts.
4. Put the plan in the canonical task or an authorized local artifact, link it from the task, and check that the first action is immediately executable. A plan is not evidence that work is done.

**Don't over-structure:** climb the ladder only when the rung below repeats: chat, then a saved prompt or one skill, then a project contract (`projects/<id>/CONTEXT.md`), then a multi-step pipeline. Put a checkpoint wherever a person would naturally stop to review; the earliest check is the cheapest correction.

When learning this workflow, read [the worked example](references/example.md).
