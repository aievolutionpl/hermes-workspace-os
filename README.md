# Hermes Workspace OS

A ready-to-use project workspace for your first week with [Hermes Agent](https://github.com/NousResearch/hermes-agent). Create a fresh folder with a task board, a place for project facts, four starter skills, and a practice task you can finish without touching real data.

[Instrukcja po polsku](README.pl.md) · [Security boundaries](SECURITY.md) · [Audit and roadmap](docs/audit-and-roadmap.md)

## Quick start

**Before you begin:** install and configure [Hermes Agent](https://hermes-agent.nousresearch.com/docs/getting-started/quickstart) with your own model provider. Use a shell with Git and Python 3.10+. On Windows, use WSL for these instructions. The scaffold itself does not need a model, network access, Python packages or credentials.

```bash
git clone https://github.com/aievolutionpl/hermes-workspace-os.git
cd hermes-workspace-os
python3 workspace.py init ../my-hermes-workspace
cd ../my-hermes-workspace
```

Open `START_HERE.md` and follow the fictional garden exercise. Start `hermes` **inside the new directory**. Project skills are optional: review `.hermes/skills/`, then use `hermes skills trust` if you want Hermes to load them. Revoke with `hermes skills untrust`. No trust is granted by the installer. On older Hermes builds without project skill discovery, ask the agent to read the local `SKILL.md` files explicitly or update Hermes.

From the cloned starter repo you can preview and inspect the workspace:

```bash
python3 workspace.py init ../another-workspace --dry-run
python3 workspace.py doctor ../my-hermes-workspace
```

`init` refuses an existing destination. It creates a local Git root for project skill discovery; it doesn't add a remote or make commits. `doctor` checks structure, not your account or model connection.

## What goes where

| File or directory | Purpose |
| --- | --- |
| `START_HERE.md` | First-run instructions and a map of the workspace |
| `TASKS.md` / `ACTIVE_CONTEXT.md` | Task board and a short pointer to what to resume |
| `memory/FACTS.md` | Confirmed project facts; separate from Hermes profile memory |
| `.hermes/skills/` | Intake, verification, handoff, and memory hygiene |
| `templates/` / `examples/` | Blank templates and a complete fictional exercise |
| `projects/`, `output/`, `local/` | Local working areas; create them when needed |

The starter does **not** install an agent, clone an existing Hermes profile, or start a gateway, cron job, or MCP server. It copies only the listed public templates. Local task notes, project work and output are ignored by Git by default. Treat Git ignore rules as accident prevention, not a security boundary.

Want automatic project instructions? After reviewing the starter, author your own `AGENTS.md` (or ignored `AGENTS.override.md` for personal notes). See [Hermes context file precedence](https://hermes-agent.nousresearch.com/docs/user-guide/features/context-files). No project instruction file is written for you.

## Contribute

Run `python3 -m unittest discover -s tests -v`. Keep examples fictional, templates free of private data and core workflows independent of specific providers. See the [contribution guide](CONTRIBUTING.md).

[MIT license](LICENSE). Community project, not an official Nous Research product.
