---
name: workspace-build
description: "Build the smallest useful version of a feature or page and leave reproducible checks. Use when the task is to implement, fix or ship working code, a script or a site."
license: MIT
metadata:
  author: AI Evolution Polska and contributors
  source: https://github.com/aievolutionpl/agent-workspace
---

# Build and ship

**Inputs:** user flow, existing stack, acceptance criteria, and whether release is authorized.

## Steps

1. Read the repo's conventions first: README, `AGENTS.md`, test command, lint config, a neighbouring file. Match them.
2. For branded work, read `projects/<client>/brain/output/AGENT_CONTEXT.md` and use `brand_tokens.css` or `brand_tokens.json` instead of inventing colours and fonts. Public copy may use only claims from `approved_claims.json`.
3. Choose one vertical slice that a user could actually use. List the files you will touch before editing.
4. Where it helps, write the failing check first (test, script or manual step) so you can prove the change.
5. Implement the smallest change consistent with the repo. No new dependency, secret or service unless the task requires it and says so.
6. Exercise the real flow and one failure path. Record the exact commands and results in `evidence/<task-id>/`.
7. Say plainly which environment the result was checked in: local, staging or production. Never deploy without explicit scope.

## Anti-patterns

- Rewriting working code that was not part of the slice.
- Claiming it works from a build that only compiled.
- Adding a framework to solve a five-line problem.
- Leaving debug output, test credentials or TODOs without a task.

## Pass / fail example

- Fail: "Added contact form, should work."
- Pass: "Form posts to `/api/contact`; `npm test` 14 passed incl. new empty-email case; manual submit on localhost:3000 returned 200 and the validation message showed for a blank field. Not deployed."

Read the [worked example](references/example.md) when running this workflow for the first time.
