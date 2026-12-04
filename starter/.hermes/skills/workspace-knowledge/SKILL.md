---
name: workspace-knowledge
description: "Turn scattered notes into linked, sourced knowledge the next agent can trust."
license: MIT
metadata:
  author: Agent Workspace contributors
  source: https://github.com/aievolutionpl/agent-workspace
---

# Linked knowledge

**Inputs:** Raw notes, sources and the project task they serve.

Write one note per idea in `projects/<task-id>/notes/`. Give each a one-line claim, its source and date, and links to related notes. Promote a claim to `memory/FACTS.md` only when it is verified and stable. Keep opinions and guesses in notes, clearly marked. Add one index note listing the notes and the open questions. Plain Markdown keeps it readable in any editor, including Obsidian.

**Pre-flight:** Each note has a source or a 'guess' label, links resolve, and nothing unverified reached Facts.

Read the [worked example](references/example.md) before the first run.
