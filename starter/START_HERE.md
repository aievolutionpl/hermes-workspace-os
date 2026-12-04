# Start here

This directory is your project workspace. Hermes still runs from your own installation and uses your own provider. No profile, credentials, gateways or schedules were copied or enabled.

| I need to… | Open |
| --- | --- |
| Resume work | [ACTIVE_CONTEXT.md](ACTIVE_CONTEXT.md), then [TASKS.md](TASKS.md) |
| Look up a stable project fact | [memory/FACTS.md](memory/FACTS.md) |
| Start a task, document a decision, or hand off work | [templates/](templates/) |

## Your first session

1. Read the four `SKILL.md` files under `.hermes/skills/`. Nothing is trusted automatically. To opt in, run `hermes skills trust` **from this directory**, after reviewing the files. `hermes skills untrust` revokes that trust.
2. Start `hermes` here using your own configured model. You can do the exercise without enabling project skills, by asking the agent to read the local files directly.
3. Paste the prompt from [the fictional garden brief](examples/community-garden/brief.md). It uses local files only; Hermes still needs its configured model to answer. This is not a model-offline mode.
4. Open the generated `output/garden-handoff.md` and compare it with the [reference handoff](examples/community-garden/expected-handoff.md). Check that `TASKS.md` contains the outcome and next step.

For your own work, create a directory under `projects/`. Keep working files there and deliverables under `output/`. Both, the task board, active context and project facts are ignored by Git on purpose. Use a separate private repository if your team needs to share project data. Never use forced Git adds for secrets. Keep credentials in your own Hermes profile or credential manager.
