# Start here

This directory is your project workspace. Your agent (Hermes, Codex, Claude Code, Cursor or another) still runs from your own installation and uses your own provider. Agents load the shared rules from [AGENTS.md](AGENTS.md); Claude Code reads them through `CLAUDE.md`. No profile, credentials, gateways or schedules were copied or enabled.

| I need to… | Open |
| --- | --- |
| Resume work | [ACTIVE_CONTEXT.md](ACTIVE_CONTEXT.md), then [TASKS.md](TASKS.md) |
| Find a fact or a decision | [memory/FACTS.md](memory/FACTS.md) or [memory/DECISIONS.md](memory/DECISIONS.md) |
| Start a task, document a decision, or hand off work | [templates/](templates/) |
| Pick a workflow | [Auto router / Automatyczny dobór skilli](ROUTER.md), then [Skill map](SKILL_MAP.md) |
| Work for a real business / Praca dla klienta | `workspace-company-brain`, then `projects/<client>/brain/output/AGENT_CONTEXT.md` |
| Update to a newer starter | `python3 workspace.py upgrade <this folder>` from the starter checkout |
| Run a daily report, weekly report or Dreaming preview | [Guide / Przewodnik](GUIDE.md) |

## Read only what you need / Czytaj tylko to, co potrzebne

```text
New session?            → ACTIVE_CONTEXT.md → TASKS.md
Need a confirmed fact?  → memory/FACTS.md
Why was it decided?     → memory/DECISIONS.md
Is it really done?      → evidence/<task-id>/
Starting real work?     → ROUTER.md / SKILL_MAP.md (one skill)
Finishing?              → TASKS.md once → stable facts → one next action
```

## Your first session

1. Use the skill map to find what you need. Nothing is trusted automatically. To opt in to project-wide discovery, review the bundles under `.agents/skills/` first, then in Hermes run `hermes skills trust` **from this directory**. `hermes skills untrust` revokes that trust.
2. Start your agent here using your own configured model. You can do the exercise without enabling project skills, by asking the agent to read the local files directly.
3. Paste the prompt from [the fictional garden brief](examples/community-garden/brief.md). It uses local files only; Your agent still needs its configured model to answer. This is not a model-offline mode.
4. Open the generated `output/garden-handoff.md` and compare it with the [reference handoff](examples/community-garden/expected-handoff.md). Check that `TASKS.md` contains the outcome and next step.

For your own work, use `projects/` and `output/`. Keep verification notes in `evidence/`, report drafts in `reports/`, and proposed improvements in `learning/`; create those directories as needed. These folders, the board, context and project memory are ignored by Git. Git ignore rules do not limit agent access. Keep credentials out of the workspace, and review files before sharing them.

For session handoffs and durable notes, read [Project memory](PROJECT_MEMORY.md).

Using another assistant or working in a chat window? / Inny agent albo sam czat? Start with [BOOTSTRAP](BOOTSTRAP.md).
