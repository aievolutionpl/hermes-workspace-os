# Worked example: Restructure

A fictional cycling club hands over a folder of 40 files: race reports, a logo, two copies of the membership rules, a script that builds the newsletter from `reports/latest.md`, and a `notes.txt` with sponsor facts.

1. Inventory lists all 40 files; nothing moves.
2. The repeating unit is the monthly newsletter.
3. Roles: the rules and logo are factory (`projects/cycling-club/reference/`), each month's reports are product (`output/NEWS-<month>/`), sponsor facts go through `workspace-memory`, the older rules copy is dead.
4. The newsletter script reads `reports/latest.md`, so that path is a live referrer. The move map moves the script's input path in the same change.
5. The map flags `Rules.md` and `rules.md` as a case-folding collision. The owner picks one.
6. After approval: copy, compare 40 hashes, remove originals, archive the dead copy under `local/_archive/`.
7. `python3 tools/check.py` passes; a cold read finds the current task in two files. `verify.md` line 1: `pass`.

AI Evolution Polska and contributors | MIT
