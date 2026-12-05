---
name: workspace-ci-triage
description: "Locate a failed build or test step and identify a verifiable fix. Use when CI is red, a workflow fails, or a matrix job behaves differently from a local run."
license: MIT
metadata:
  author: AI Evolution Polska and contributors
  source: https://github.com/aievolutionpl/agent-workspace
---

# Diagnose a failing CI job

Start with the failing revision, workflow, job, matrix values and step. Use a log excerpt or a link to the run. Record the first error that explains the failure and distinguish it from skipped steps or cleanup output.

- Compare the workflow command, working directory, runtime, dependencies and environment with the last passing run. Identify the smallest difference that could explain the error.
- Run the same check in a clean local environment when available. Change one variable at a time. If a hosted runner or service is required, record what can be checked locally and what needs the runner.
- For a diagnosis request, return the evidence, likely cause, proposed change and command that could disprove it. When a fix is in scope, preserve the original checks, make the smallest justified change and rerun the failing command plus relevant neighbouring checks.
- Report local and hosted results separately, with the tested revision. A retry of the same revision can inform a flaky-test investigation. One passing retry alone cannot establish the cause.

The handoff should let another developer open the exact failed step, understand the change and see which environment still needs verification.

See the [worked example](references/example.md) for a fictional decision and its evidence.
