# Changelog

## 2.3.0

- Three new skills cover campaign measurement, failing CI jobs and backlog priorities, with English and Polish router signals and worked examples.
- The router surfaces an ambiguity when an unrelated skill ties both Meta Ads and Ad Creative.
- The workspace walk skips ignored directories before descending into them. Invalid upgrade manifests now stop the CLI with a recovery message before any writes.

## 2.2.0

- Read-only EN/PL skill router integrated into agent instructions, with explicit overrides, ambiguity fallback, client preflight and JSON output. No automatic external actions or skill installs.
- Six portable skills: router, humanizer, improve, ad-creative, social-content and visual-qa. All include fictional worked examples and MIT licensing.
- Meta Ads connects test planning to art direction and visual QA, with optional pinned production tooling. Social Motion Studio added to the catalog.
- 33 bundled skills; bilingual README, SVG labels and onboarding updated. Router coverage, privacy, CLI and sequence tests added.
- Existing manifest upgrade rules preserve user edits and memory; new router files are added as ordinary shipped files.

## 2.1.0

Patterns adapted from [Interpretable Context Methodology](https://arxiv.org/abs/2603.16021) (Van Clief & McDermott) and [RinDig/icm-architect](https://github.com/RinDig/icm-architect) (MIT). Ideas only; no code copied.

- New skill `workspace-restructure`: inventory, classify (catalog, contract, factory, product, dead), find referrers, approved move map with case-folding check, copy-verify-remove, walk test.
- `templates/CONTEXT.md`: project contracts with exact inputs (this run vs every run), a Do NOT load line, process, outputs and check. `workspace-intake` creates one for repeating projects.
- Factory vs product: stable material in `projects/<id>/reference/`, each run in `output/<task-id>/`.
- Verdict on line 1 of `evidence/<task-id>/verify.md` (`pass`, `fail: <why>`, `blocked: <why>`); a fail stops the work.
- `tools/check.py`: broken relative links, `@` imports and contract inputs, oversized routing files, task verdicts. `doctor` runs it as warnings.
- `tools/index.py`: generated `_index.md` from note frontmatter and headings; `workspace-knowledge` uses it.
- `--gemini` adds `GEMINI.md`, a one-line pointer to `AGENTS.md`.
- `workspace-plan` gained the don't-over-structure ladder; handoff and continuity read status from disk.
- ICM Architect pinned in the catalog.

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
