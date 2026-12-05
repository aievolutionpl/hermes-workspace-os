# Changelog

## 2.0.0

### Portable across agents
- Skills moved from `.hermes/skills/` to `.agents/skills/`, the Agent Skills location read by Hermes, Codex, Cursor, OpenCode and Copilot.
- Every workspace ships `AGENTS.md` (read order and rules) and `CLAUDE.md`, which imports it for Claude Code.
- `init --claude` mirrors the skills into `.claude/skills/` for Claude Code.

### New skill
- `workspace-company-brain`: builds or loads a source-backed company brain per client with [Company Brain Builder](https://github.com/aievolutionpl/company-brain). Marketing, reels, Meta ads, SEO and design skills read its `AGENT_CONTEXT.md` and publish only `approved_claims.json` claims. Build uses its brand tokens. Pinned in the catalog.

### Upgrades and checks
- `upgrade` brings an existing workspace (2.x or 1.x) to the current starter. A hash manifest in `.workspace/manifest.json` separates untouched files from your edits; edited files are kept and the new version goes to `.workspace/incoming/`.
- `doctor` validates every skill against the Agent Skills spec, checks `memory/ACTIVITY.json`, scans for common credential formats and warns about legacy copies and unmerged upgrades.
- `check-skills` validates the bundled skills; CI runs it with the tests on Linux, macOS and Windows (Python 3.10 and 3.13). A weekly job checks pinned catalog links. Tagging `v*` publishes a release zip of a ready workspace.
- `init --track-memory` lets Git track the board, context, memory and evidence for private repositories.

### Skills
- All 26 descriptions say what the skill does and when to use it.
- One author and source for every skill; repeated footer lines removed.
- `workspace-verify`, `workspace-intake`, `workspace-handoff`, `workspace-memory` and `workspace-build` now include templates, anti-patterns and pass/fail examples.

### Docs and assets
- README images converted to WebP (about 9 MB to under 400 KB in total); emoji removed from headings.
- The skill list lives in `workspace.py`; the `.gitignore` allowlist is generated from it and tests catch drift in the docs.

## 1.x
Initial public starter: `init`, `doctor`, `bootstrap`, 25 skills in `.hermes/skills/`, local reports and Dreaming.
