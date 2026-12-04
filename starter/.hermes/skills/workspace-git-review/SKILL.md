---
name: workspace-git-review
description: "Review a Git change for correctness, safety and missing evidence without changing the repository."
license: MIT
metadata:
  author: AI Evolution Polska and contributors
  source: github.com/aievolutionpl/hermes-workspace-os
---

# Read-only Git review

1. Preflight: establish the repository, intended base and review scope; inspect the working-tree status without modifying it. If the base is ambiguous, ask rather than silently choosing one.
2. Read the relevant diff and surrounding code and tests. Trace changed behavior to its callers and contract. Keep the review read-only: do not modify files, stage, commit, push or run commands that change external state.
3. Identify actionable defects with file and line references, impact and the conditions under which they occur. Assess security by inspection only: do not reproduce vulnerabilities or execute exploits. Mention tests absent or not run.
4. Return findings in severity order, then open questions and verification limits. If nothing actionable is found, say so without claiming the change is defect-free.

When learning this workflow, read [the worked example](references/example.md).

Feedback: [open or check an issue](https://github.com/aievolutionpl/hermes-workspace-os/issues) without including private task data.

Read-only Git review: AI Evolution Polska and contributors | MIT
