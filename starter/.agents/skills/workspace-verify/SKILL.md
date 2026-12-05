---
name: workspace-verify
description: "Check the actual artifact against its acceptance criteria and record pass, fail and blocked separately. Use before saying done, delivering, merging or marking a task complete."
license: MIT
metadata:
  author: AI Evolution Polska and contributors
  source: https://github.com/aievolutionpl/agent-workspace
---

# Verification

Done means someone checked the saved artifact against written criteria. A success message, an exit code or a plan is not evidence.

## Steps

1. Open the task in `TASKS.md` and copy its acceptance criteria. If there are none, stop and run `workspace-intake` first.
2. Open the saved artifact itself (file, page, export, diff). Never verify a description of it.
3. For each criterion pick the smallest check that actually exercises it:
   - text or report: compare each claim with its source line;
   - code: run the test, command or flow that covers the behaviour, including one failure path;
   - visual: render or open it at the target size and look;
   - data: recompute one total or sample row by hand.
4. Record every criterion as `pass`, `fail` or `blocked` with the exact check in `evidence/<task-id>/verify.md` (template below).
5. Only when every criterion is `pass` may the task move to done. Otherwise keep it open and name the failing or blocked item as the next action.

## Evidence note template

```markdown
# Verify <task-id> (<YYYY-MM-DD>)
Artifact: output/<task-id>/<file>
| Criterion | Check performed | Result |
| --- | --- | --- |
| ... | ... | pass / fail / blocked: reason |
Not checked: <anything out of scope, stated plainly>
```

## Anti-patterns

- Marking done because the agent said "completed" or a command printed nothing.
- Checking that a file exists instead of what it says.
- Silently dropping a criterion that could not run. Write `blocked` and why.
- Fixing the artifact during verification without recording the failed first check.

## Pass / fail example

- Fail: "Report verified" with no path, criteria or checks.
- Pass: three criteria in a table, each with the check performed, one `blocked: no access to analytics`, task left open with that as the next action.

When learning this workflow, read [the worked example](references/example.md).
