![Hermes Workspace OS — a home for your work with Hermes Agent](assets/workspace-banner.png)

# Hermes Workspace OS

**Give Hermes a project folder it can pick up again tomorrow.** Start with a task board, notes about where to resume, a place for confirmed project facts, and four project skills. The starter shows you how to go from a brief to a saved, checked result instead of leaving the work in a chat transcript.

[Read in Polish](README.pl.md) · [Quick start](#quick-start) · [First task](#your-first-task) · [Security boundaries](SECURITY.md)

## Quick start

You need **Git**, **Python 3.10+**, and [Hermes Agent configured with your model provider](https://hermes-agent.nousresearch.com/docs/getting-started/quickstart). On Windows, use WSL. The scaffold itself needs no provider credentials or extra Python packages.

```bash
git clone https://github.com/aievolutionpl/hermes-workspace-os.git
cd hermes-workspace-os
python3 workspace.py init ../my-hermes-workspace
cd ../my-hermes-workspace
```

Open `START_HERE.md`. To enable the four project skills, review `.hermes/skills/` and run `hermes skills trust` **inside the generated workspace**. You can undo that with `hermes skills untrust`. Without trust, you can still ask Hermes to read the local `SKILL.md` files directly.

## Your first task

Launch `hermes` from the generated workspace. Paste the prompt in [the fictional garden brief](starter/examples/community-garden/brief.md). Hermes should save `output/garden-handoff.md`, record the outcome in `TASKS.md`, and leave the unfilled watering slot unresolved. Compare the result with [the reference handoff](starter/examples/community-garden/expected-handoff.md). No messages are part of this exercise.

![Four steps: read the brief, write a handoff, verify the open slot, and update the task board](assets/first-task-flow.png)

## What goes where

![Map of the project: first-run guide, task board and current context, project facts, skills, templates and examples](assets/workspace-map.png)

| Path in the new workspace | Use it for |
| --- | --- |
| `START_HERE.md` | First-run instructions and navigation |
| `TASKS.md` | Task status, evidence and next actions |
| `ACTIVE_CONTEXT.md` | What to resume now, without duplicating the task board |
| `memory/FACTS.md` | Confirmed project facts, separate from Hermes profile memory |
| `.hermes/skills/` | Intake, verification, session handoff and memory hygiene |
| `templates/` and `examples/` | Reusable forms and the fictional practice task |
| `projects/`, `output/`, `local/` | Working files and outputs; create these folders as needed |

This starter does **not** install Hermes, grant project trust, copy profiles, or start gateways, jobs or integrations. Your working notes and outputs are ignored by Git by default. Treat ignore rules as accident prevention, not access control. To add automatic project instructions later, author your own `AGENTS.md`; see [Hermes context files](https://hermes-agent.nousresearch.com/docs/user-guide/features/context-files).

## Preview, inspect or contribute

Run these commands from the **cloned starter repository**, not from the generated workspace:

```bash
python3 workspace.py init ../another-workspace --dry-run
python3 workspace.py doctor ../my-hermes-workspace
python3 -m unittest discover -s tests -v
```

`init` refuses any existing destination and initializes a local Git root without a remote or commits. `doctor` checks the generated structure, not your model or credentials. See the [contribution guide](CONTRIBUTING.md) and [audit and roadmap](docs/audit-and-roadmap.md).

[MIT license](LICENSE) · Community project by AI Evolution Polska; not an official Nous Research product.
