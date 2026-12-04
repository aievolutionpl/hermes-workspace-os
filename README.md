![Hermes Workspace OS — a home for your work with Hermes Agent](assets/workspace-banner.png)

# Hermes Workspace OS

**A portable project workspace for AI agents, with native Hermes support.** Start with 19 project skills, a task board, and separate homes for facts, decisions and evidence. Close work with daily and weekly reports, then use Dreaming to turn recurring issues into proposals you can review.

[Read in Polish](README.pl.md) · [Quick start](#quick-start) · [First task](#your-first-task) · [Security boundaries](SECURITY.md)

## Quick start

You need **Python 3.10+** for the installer and **Git** for native Hermes discovery. Download the starter as a ZIP and use `--no-git` if you only need a plain folder. The scaffold needs no model credentials or extra Python packages. For native usage, see [Hermes setup](https://hermes-agent.nousresearch.com/docs/getting-started/quickstart).

```bash
git clone https://github.com/aievolutionpl/hermes-workspace-os.git
cd hermes-workspace-os
python3 workspace.py init ../my-hermes-workspace
cd ../my-hermes-workspace
```

Open `START_HERE.md`. For project skill discovery, review `.hermes/skills/` and run `hermes skills trust` **inside the generated workspace**. You can undo that with `hermes skills untrust`. Without trust, you can still ask Hermes to read a specific local `SKILL.md` directly.

## Connect your agent

- **Hermes:** use optional native discovery inside the generated Git workspace.
- **Codex, Claude Code, Cursor or another file-capable agent:** open the generated folder and paste the prompt from [BOOTSTRAP](starter/BOOTSTRAP.md). It reads one selected Markdown skill explicitly.
- **Chat only:** run `python3 workspace.py bootstrap --skill workspace-reels` from the starter checkout and paste the packet alongside your brief. You save the result yourself. Native tool support varies by agent.

## Your first task

Launch `hermes` from the generated workspace. Paste the prompt in [the fictional garden brief](starter/examples/community-garden/brief.md). Hermes should save `output/garden-handoff.md`, record the outcome in `TASKS.md`, and leave the unfilled watering slot unresolved. Compare the result with [the reference handoff](starter/examples/community-garden/expected-handoff.md). No messages are part of this exercise.

![Four steps: read the brief, write a handoff, verify the open slot, and update the task board](assets/first-task-flow.png)

## Reports and Dreaming

See [the daily loop and demo commands](starter/GUIDE.md). The preview tool reads only an explicit project journal. Daily and weekly views summarize the latest recorded status within the selected dates. Dreaming flags repeated lesson keys backed by different tasks and evidence files; it never rewrites memory or skills. Try the fictional journal before adding real entries.

Need a workflow beyond the starter? The [upstream skill catalog](starter/SKILL_CATALOG.md) links to pinned GitHub sources and explains what each skill needs. Nothing from the catalog is installed automatically.

## What goes where

![Map of the project: first-run guide, task board and current context, project facts, skills, templates and examples](assets/workspace-map.png)

| Path in the new workspace | Use it for |
| --- | --- |
| `START_HERE.md` | First-run instructions and navigation |
| `TASKS.md` | Task status, evidence and next actions |
| `ACTIVE_CONTEXT.md` | What to resume now, without duplicating the task board |
| `memory/` | Confirmed facts, decisions and an opt-in activity journal, separate from profile memory |
| `.hermes/skills/` | [19 project workflows](starter/SKILL_MAP.md): design, marketing, reels, Meta Ads, SEO, building, Step Beyond, and project operations |
| `templates/` and `examples/` | Reusable forms and the fictional practice task |
| `projects/`, `output/`, `local/` | Project briefs, deliverables and working files; created during setup |
| `evidence/`, `reports/`, `learning/` | Verification notes, report drafts and improvement proposals; created during setup |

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
