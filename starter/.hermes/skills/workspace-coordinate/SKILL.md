---
name: workspace-coordinate
description: "Coordinate scoped parallel work with single-writer ownership and evidence-based handoffs."
license: MIT
metadata:
  author: AI Evolution Polska and contributors
  source: github.com/aievolutionpl/hermes-workspace-os
---

# Workspace coordination

1. Preflight: define the shared outcome, permitted data, destinations, boundaries and available workers. Do not delegate unless each worker has the scoped data and access needed for its assignment.
2. Partition work by deliverable and assign exactly one writer per shared file. Other workers may review read-only; resolve overlapping ownership before work begins. Record dependencies and who integrates the results.
3. Give each worker a structured handoff: objective, allowed inputs, owned files, exclusions, acceptance checks, expected evidence and blocker reporting. Never include secrets or unrelated private material.
4. Collect actual artifact paths, checks run and results, unresolved issues and next actions. The integration owner inspects artifacts against the original criteria; a worker's success message alone is not verification.

When learning this workflow, read [the worked example](references/example.md).

Feedback: [open or check an issue](https://github.com/aievolutionpl/hermes-workspace-os/issues) without including private task data.

Workspace coordination: AI Evolution Polska and contributors | MIT
