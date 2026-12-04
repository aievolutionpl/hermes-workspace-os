# Activity entry

Edit `memory/ACTIVITY.json`, an array of entries. Record a material change (not every tool call). One entry per task per local calendar date; update that day’s snapshot if it changes. Keep the real task status in `TASKS.md`.

```json
{
  "date": "2030-04-07",
  "task": "EXAMPLE-1",
  "state": "blocked",
  "summary": "No confirmed owner for the weekend shift.",
  "evidence": "evidence/weekend-shift.md",
  "lesson": "verify-owner"
}
```

`state`: `done`, `blocked`, or `in-progress`. `task` and optional lesson key use letters, digits and hyphens, starting with a letter or digit (up to 40 characters). Use `""` for no lesson. Summaries must be printable, single line, at most 180 characters. Evidence is an actual local Markdown note under `evidence/`; use letters, digits, underscores and hyphens in path components. No raw transcripts, credentials, personal data, or blind copies from external sources.

A lesson key is a hypothesis label, not permission to change memory. Use it consistently for truly comparable cases. An empty or partial journal does not imply inactivity. Keep old evidence paths available while entries refer to them, or archive those entries separately.
