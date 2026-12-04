---
name: workspace-automation-plan
description: "Design a staged automation proposal without changing live schedules, integrations or delivery."
license: MIT
metadata:
  author: AI Evolution Polska and contributors
  source: github.com/aievolutionpl/hermes-workspace-os
---

# Automation planning

1. Preflight: define the intended outcome, authorized data, trigger, recipient and explicit exclusions. If any critical permission or recipient is unknown, mark it unresolved; do not infer authorization.
2. Draft a stage-only design covering input validation, least privilege, failure and retry handling, deduplication, budget, stop control and rollback. Specify quiet behavior for missing or unchanged inputs.
3. Design isolated tests with fictional data: baseline and failure produce no delivery, a qualifying event produces the expected staged result, and duplicates do not repeat it. Record evidence expected from each test; do not claim tests ran unless they did.
4. Present the plan and explicit future approval gate. Do not create, edit, run, pause or remove live cron jobs, activate integrations, or send messages as part of planning.

When learning this workflow, read [the worked example](references/example.md).

Feedback: [open or check an issue](https://github.com/aievolutionpl/hermes-workspace-os/issues) without including private task data.

Automation planning: AI Evolution Polska and contributors | MIT
