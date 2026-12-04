---
name: workspace-build
description: "Build a small useful feature with a verifiable handoff."
license: MIT
metadata:
  author: Workspace OS contributors
  source: https://github.com/aievolutionpl/hermes-workspace-os
---

# Build and ship

**Inputs:** User flow, existing stack, acceptance checks, and release authorization.

Inspect existing conventions. Pick one vertical slice, list files and write a failure case where useful. Build the smallest implementation consistent with the repo; leave secrets and dependencies outside the task unless required.

**Pre-flight:** Exercise the real flow and the failure path. Record exact checks and distinguish a local result, staging and production. Never deploy without explicit scope.

Read the [worked example](references/example.md) when running this workflow for the first time.

For methodology feedback, check existing issues before drafting a report for the source repository.

Build and ship: Workspace OS contributors | MIT
