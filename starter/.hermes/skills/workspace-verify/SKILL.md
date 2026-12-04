---
name: workspace-verify
description: "Verify a workspace deliverable before marking it complete; compare the actual artifact against its acceptance criteria."
license: MIT
metadata:
  author: AI Evolution Polska and contributors
  source: github.com/aievolutionpl/hermes-workspace-os
---

# Verification

1. Read the task and its criteria. Inspect the saved artifact, not a proposed result or a success message.
2. Check each claim against its source. For commands or code, run the smallest check that actually exercises the intended behavior.
3. Record checked, failed and blocked criteria separately. If a criterion cannot run, leave the task open or mark the gap explicitly.
4. Before delivery, reread the criteria against the recorded evidence and include the artifact path.

When learning this workflow, read [the worked example](references/example.md).

Feedback: [open or check an issue](https://github.com/aievolutionpl/hermes-workspace-os/issues) without including private task data.

Verification: AI Evolution Polska and contributors | MIT
