---
name: workspace-knowledge
description: "Turn scattered notes into linked, sourced knowledge with an index the next agent can trust. Use when notes, exports or research pile up without structure."
license: MIT
metadata:
  author: AI Evolution Polska and contributors
  source: https://github.com/aievolutionpl/agent-workspace
---

# Linked knowledge

**Inputs:** Raw notes, sources and the project task they serve.

Write one note per idea in `projects/<task-id>/notes/`. Give each a one-line claim, its source and date, and links to related notes. Promote a claim to `memory/FACTS.md` only when it is verified and stable. Keep opinions and guesses in notes, clearly marked. Give notes frontmatter `description:` and, where useful, `status:`, then generate the index with `python3 tools/index.py projects/<task-id>/notes` (never edit `_index.md` by hand). Keep open questions in their own note. Plain Markdown keeps it readable in any editor, including Obsidian.

**Pre-flight:** Each note has a source or a 'guess' label, `python3 tools/check.py` shows no broken links, and nothing unverified reached Facts.

Read the [worked example](references/example.md) before the first run.
