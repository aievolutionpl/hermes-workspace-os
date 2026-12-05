# Contributing

Use generic scenarios written from scratch. A new starter skill should have a narrowly defined trigger, a check before delivery, a worked example, and no provider or account dependency. Don't add runtime configuration, a profile backup, real work records or integrations that start on install.

Run `python3 workspace.py check-skills`, `python3 -m unittest discover -s tests -v` and `git diff --check`. CI runs the same checks on Linux, macOS and Windows. Repository conventions for agents are in [AGENTS.md](AGENTS.md). To try the full user path, create a new workspace, run `doctor`, then follow `START_HERE.md`. If you try native skill discovery, use a separate Hermes profile and review the skill files before trusting the generated Git root.

When changing the installed payload, update `workspace.py` (and make sure `upgrade` handles the change), the independent release checks in `tests/`, and both onboarding languages. Never stage private files using `git add -f`. For work involving potential secrets, follow [SECURITY.md](SECURITY.md).
