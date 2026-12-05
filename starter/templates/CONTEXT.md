# {folder} - {its one job in five words}

One job: {the single thing done or kept here}.
status: {briefed | active | paused | done}

## Inputs
- Working (this run): `{path to what this run works on, e.g. projects/<id>/brief.md}`
- Reference (every run): `{stable rules: projects/<id>/reference/voice.md, brain/output/AGENT_CONTEXT.md}`

Do NOT load: {what an eager agent would wrongly pull in: other clients, old runs, the whole catalog}.

## Process
1. If an input is missing or empty, stop and say which.
2. {The work, following the reference files. A step that is code names its command: Run `python3 tools/...`.}
3. {Hard limits worth restating: length, count, format.}

## Outputs
- `{artifact}` -> `output/{task-id}/`

## Check
{One concrete act: a person reads it aloud / a script confirms the totals / workspace-verify against the task criteria.}
The verdict goes on line 1 of `evidence/{task-id}/verify.md`: `pass`, `fail: <why>` or `blocked: <why>`. A fail stops the work there.
