# Connect your agent / Podłącz agenta

Use this workspace with any assistant that can read Markdown. Native skill discovery, file writes, model access and tools depend on your assistant and its permissions. This setup never changes an agent profile, installs dependencies, schedules jobs or publishes work.

## 1. Create the workspace / Utwórz workspace

From the starter checkout, choose a **new** path outside this checkout and outside your agent’s configuration directories. Run `python3 workspace.py init ../my-workspace --dry-run`, then run it without `--dry-run` after reviewing the paths. Run `python3 workspace.py doctor ../my-workspace` to inspect it. For a standalone folder without Git, use `--no-git` on both commands. On Windows, `py -3` can replace `python3` if the launcher is installed.

Nie wskazuj istniejącego projektu ani katalogu konfiguracji agenta. Instalator sam tworzy `projects/`, `output/`, `evidence/`, `reports/`, `learning/` i `local/`. Gdy nie masz terminala, rozpakuj katalog `starter/` do nowego folderu (także pliki ukryte) i utwórz te sześć podfolderów ręcznie. To tryb ręczny, bez wykrywania skilli przez Hermesa, dopóki nie utworzysz repo Git i nie nadasz zaufania.

## 2. Pick a connection / Wybierz tryb

- **Hermes:** open the generated Git workspace, read [START_HERE](START_HERE.md), review `.agents/skills/` and only then run `hermes skills trust` if you want native discovery. Manual reading works without trust.
- **Codex, Cursor, OpenCode or Copilot:** open the generated folder. They read `AGENTS.md` and discover `.agents/skills/` natively.
- **Claude Code:** create the workspace with `--claude` (or run `python3 workspace.py upgrade <folder> --claude`) so skills are mirrored into `.claude/skills/`; `CLAUDE.md` imports `AGENTS.md`.
- **Any other file-capable assistant:** open the folder and paste the prompt below. The agent reads the named Markdown file directly. No automatic integration or configuration write is assumed.
- **Chat only:** in the starter checkout run `python3 workspace.py bootstrap --skill workspace-reels` (replace the name using [the map](SKILL_MAP.md)). Paste the printed instructions and your authorized brief into the chat. Ask for filename-labelled outputs; save them yourself. Do not upload `local/`, secrets, or customer data.

> Open START_HERE.md in this project, then read ACTIVE_CONTEXT.md, TASKS.md and SKILL_MAP.md. For meaningful work use the local router in ROUTER.md, or choose from the map if no shell is available. Tell me which skill matches the current task and open only its SKILL.md and relevant references. Work in the project folder only. If the workspace has not been created, show me the exact new path and preview before creating it. If you cannot read or write files, say so and return drafts labelled with intended filenames. Do not touch my agent profile or publish anything.

## 3. First task / Pierwsze zadanie

Put a non-sensitive brief in `projects/<project-id>/brief.md`. Give one agent ownership of each shared record. Record the task in `TASKS.md`; save deliverables under `output/<task-id>/` and verification notes under `evidence/<task-id>/`. Update `ACTIVE_CONTEXT.md` once at handoff. For cross-session handoffs, see [Project memory](PROJECT_MEMORY.md). For reports and Dreaming, see [the working guide](GUIDE.md). For terminal-based reviews, pick `workspace-codex-cli` or `workspace-agent-cli` from the skill map. For specialist upstream tools, see the [pinned catalog](SKILL_CATALOG.md).
