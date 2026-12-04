---
name: workspace-codex-cli
description: "Run a scoped Codex review or coding task and independently verify its handoff."
license: MIT
metadata:
  author: Agent Workspace contributors
  source: https://github.com/aievolutionpl/agent-workspace
---

# Codex CLI

**Inputs:** A trusted checkout, Codex already installed and signed in by the user, an explicit scope and an expected check.

Start with `codex --version` and `codex exec --help`; options can vary by version. Start from the project root. For a read-only review, use `codex exec --sandbox read-only "Review the current change; cite files and do not edit anything."` For authorized edits, use the smallest write scope supported by the installed CLI. Never copy credentials into the workspace or delegate private inputs to another provider without permission. See the [official Codex CLI docs](https://developers.openai.com/codex/cli).

**Pre-flight:** Read the real diff and run the project checks independently. A Codex exit code or summary does not prove the change works.

Read the [worked example](references/example.md) before the first run.
