---
name: workspace-grill
description: "Stress-test a plan with the hard questions before work starts. Use when a plan is risky, expensive, vague or when the user asks to challenge, grill or poke holes in it."
license: MIT
metadata:
  author: AI Evolution Polska and contributors
  source: https://github.com/aievolutionpl/agent-workspace
---

# Grill the plan

**Inputs:** A brief or plan, its owner, deadline and the success measure.

Ask at most seven questions, one per risk: who decides, what done looks like, what is missing, what could break, what it costs, what is reversible, and what we will not do. Answer each from the brief or mark it open. Turn every open answer into a task with an owner, or into a stated assumption the owner approves. Stop when the plan survives every question or the owner pauses it.

**Pre-flight:** Every question is answered or tracked, assumptions are named, and the plan now has a measurable done state.

Read the [worked example](references/example.md) before the first run.
