---
name: workspace-agent-cli
description: "Choose Claude Code, OpenCode or another CLI and hand off one bounded task."
license: MIT
metadata:
  author: Agent Workspace contributors
  source: https://github.com/aievolutionpl/agent-workspace
---

# Choose an agent CLI

**Inputs:** An approved tool and provider, a trusted local folder, supported permissions and a task packet.

Choose one CLI, verify its official docs and inspect its local `--help`. Start with read-only inspection or a disposable checkout. Give the worker the goal, allowed paths, test command and stop condition. Share only the files approved for that provider. If CLI access is unavailable, run the workspace task manually and keep the same acceptance checklist. See [Claude Code](https://code.claude.com/docs/en/overview) or [OpenCode](https://opencode.ai/docs/cli/).

**Pre-flight:** Inspect changed paths, outputs and check results. Keep login, installs, remote writes and deployments separate from a review request.

Read the [worked example](references/example.md) before the first run.
