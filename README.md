![Hermes Workspace OS — a home for your work with Hermes Agent](assets/workspace-banner.png)

# Hermes Workspace OS

**Give Hermes a project folder it can pick up again tomorrow.** Start with 12 project skills, a task board, and separate homes for facts, decisions and evidence. Close work with daily and weekly reports, then use Dreaming to turn recurring issues into proposals you can review.

[Read in Polish](README.pl.md) · [Quick start](#quick-start) · [First task](#your-first-task) · [Security boundaries](SECURITY.md)

## Quick start

You need **Git**, **Python 3.10+**, and [Hermes Agent configured with your model provider](https://hermes-agent.nousresearch.com/docs/getting-started/quickstart). On Windows, use WSL. The scaffold itself needs no provider credentials or extra Python packages.

```bash
git clone https://github.com/aievolutionpl/hermes-workspace-os.git
cd hermes-workspace-os
python3 workspace.py init ../my-hermes-workspace
cd ../my-hermes-workspace
```

Open `START_HERE.md`. For project skill discovery, review `.hermes/skills/` and run `hermes skills trust` **inside the generated workspace**. You can undo that with `hermes skills untrust`. Without trust, you can still ask Hermes to read a specific local `SKILL.md` directly.

## Your first task

Launch `hermes` from the generated workspace. Paste the prompt in [the fictional garden brief](starter/examples/community-garden/brief.md). Hermes should save `output/garden-handoff.md`, record the outcome in `TASKS.md`, and leave the unfilled watering slot unresolved. Compare the result with [the reference handoff](starter/examples/community-garden/expected-handoff.md). No messages are part of this exercise.

![Four steps: read the brief, write a handoff, verify the open slot, and update the task board](assets/first-task-flow.png)

## Reports and Dreaming

See [the daily loop and demo commands](starter/GUIDE.md). The preview tool reads only an explicit project journal. Daily and weekly views summarize the latest recorded status within the selected dates. Dreaming flags repeated lesson keys backed by different tasks and evidence files; it never rewrites memory or skills. Try the fictional journal before adding real entries.

Need a workflow beyond the starter? The [upstream skill catalog](docs/skill-catalog.md) links to pinned GitHub sources and explains what each skill needs. Nothing from the catalog is installed automatically.

## What goes where

![Map of the project: first-run guide, task board and current context, project facts, skills, templates and examples](assets/workspace-map.png)

| Path in the new workspace | Use it for |
| --- | --- |
| `START_HERE.md` | First-run instructions and navigation |
| `TASKS.md` | Task status, evidence and next actions |
| `ACTIVE_CONTEXT.md` | What to resume now, without duplicating the task board |
| `memory/` | Confirmed facts, decisions and an opt-in activity journal, separate from profile memory |
| `.hermes/skills/` | [12 project workflows](starter/SKILL_MAP.md), from intake and research to coordination and Dreaming |
| `templates/` and `examples/` | Reusable forms and the fictional practice task |
| `evidence/`, `reports/`, `learning/` | Local verification notes, report drafts and proposals; create as needed |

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
