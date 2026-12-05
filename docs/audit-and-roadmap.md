# Audit and implementation plan

## Operations audit, 5 December 2026

Scope: starter installation and upgrade, the local EN/PL router, the Markdown walk, and workflows for marketing, development and work planning. The starting revision was `1085089` (2.2.0). All 29 existing unit tests passed before the changes.

| Finding at that revision | Change in 2.3.0 | Evidence to repeat |
| --- | --- | --- |
| “Assess campaign performance” and “Przeanalizuj wyniki kampanii” selected campaign planning. The measurement decision was missing. | Added campaign measurement with denominators, attribution windows, aggregate inputs and a worked cost-per-signup calculation. | Route either brief and open the [example](../starter/.agents/skills/workspace-campaign-measurement/references/example.md). |
| “Diagnose a failing CI job” and “Ustal priorytety backlogu” returned `no_match`. | Added CI diagnosis and backlog triage. The first ends with a verifiable command. The second ranks existing task IDs against capacity and dependencies. | Run the [router tests](../tests/test_router.py) and compare the [CI](../starter/.agents/skills/workspace-ci-triage/references/example.md) and [backlog](../starter/.agents/skills/workspace-backlog-triage/references/example.md) examples. |
| A tie across SEO, Meta Ads and Ad Creative silently selected Meta Ads. | Limited the special case to the two related skills. A third equally strong intent now yields `ambiguous`. | Route `SEO and Meta Ads ad creative`. Inspect the candidates before choosing. |
| The Markdown walker filtered ignored paths after traversing them. | Prune ignored directory names during traversal. | On Python 3.12/Linux, a 2.2.0 workspace with a Claude mirror and 100 fictional packages under `node_modules/package-N/docs/` yielded the same 159 Markdown files before and after the change. Directory scans inside `node_modules` fell from 402 to zero. This count measures directory enumeration only. |
| A malformed version manifest could raise a traceback or interpret a string option as a boolean. | Validate the recorded version, options and file hashes before planning any writes. | The [workspace tests](../tests/test_workspace.py) cover invalid manifests, a missing guide and an unchanged target on failure. |

A local upgrade from an actual 2.2.0 workspace preserved an edited task board, retained the Gemini pointer and installed the new skills into both the canonical folder and the enabled Claude mirror. A second preview proposed zero additions or updates.

### What informed the changes

- Keep names and triggers distinct, and open the worked example on demand. [Agent Skills specification](https://agentskills.io/specification)
- Use consistent campaign parameters when aggregate exports show missing attribution. [Google Analytics campaign URL guidance](https://support.google.com/analytics/answer/10917952)
- Identify the particular job and failed step before proposing a fix. [GitHub Actions workflow logs](https://docs.github.com/en/actions/how-tos/monitor-workflows/use-workflow-run-logs)
- Track dependencies and owners against the existing task record. [GitHub Projects practices](https://docs.github.com/en/issues/planning-and-tracking-with-projects/learning-about-projects/best-practices-for-projects)

### Next investment

1. Collect a small, anonymised set of actual Polish and English briefs with expected outcomes, including ties and tasks that need no skill. Evaluate changes on held-out examples before expanding keyword coverage. The regression cases in this repository measure known examples only.
2. Trial the three workflows on representative inputs. Check that the campaign note reconciles to the export, another developer can verify the CI diagnosis, and a team member can pick the next unblocked task. Record where a human had to correct the output.
3. Consider a read-only CSV importer only if those trials repeatedly require the same mapping from export columns. Keep provider-specific connectors optional, with a sample input and a documented contract.

## Earlier audits

## Baseline: `4dcf7d6`

- **Useful foundation:** the original public guide separated durable memory, skills, task context and verification. Keep those concepts.
- **P0 — installation mismatch:** `main` contained 23 tracked files, 19 guide modules and one `SKILL.md`. The README installed that one guide into a global skill directory. It created no workspace, task board, memory scaffolding, sample project or testable first-run path. No releases or CI were present.
- **P0 — public/private boundary:** public docs included personal examples and references to local skill names. The replacement working tree uses only neutral examples and starter skills written for this repository. Git history is a separate surface; removing text from `main` cannot erase old commits, forks or commit author metadata. The existing public refs were scanned for recognizable credentials with Gitleaks: no findings. That is not a guarantee that no sensitive information has ever been included or copied elsewhere.
- **P1 — no progressive onboarding:** the first-run instructions introduced a virtual team and scheduled jobs before a first verified use. A separate public branch (`af85ec7`) added generic workflow notes and a content check, but not a workspace installer. Its public handoff and validation ideas are incorporated without merging the branch.

## Design choice

- **Copy a guide to the profile:** little code, but leaves beginners assembling the actual workspace. Rejected.
- **Create a separate project workspace (chosen):** `START_HERE.md` guides the user; a project owner can optionally author `AGENTS.md` for automatically loaded local conventions; task state has one board; active context is a short handoff; stable project facts have their own note; opt-in project skills stay in the Git checkout. This is a workspace, not a second Hermes installation or agent backup.
- **Distribute a named profile:** useful for a separately maintained preset or team. [Native profile distributions](https://hermes-agent.nousresearch.com/docs/user-guide/profile-distributions) deliberately exclude user-owned workspace and memory, so a profile by itself would not deliver this repo's core result. Do not ship or change a profile in the first version.

## Implementation and acceptance

1. **Scaffold:** add `workspace.py` and `starter/`. `init TARGET --dry-run` must print the exact planned payload without writes. `init TARGET` creates a separate Git workspace from an explicit file list; reject existing targets, symlinks in the shipped source, and targets inside the source checkout or Hermes home. No imports from the user's installation, network calls, credential reads, package installs, profile edits or auto-trust.
2. **First task:** start from a completely fictional project. The beginner reads instructions, creates a short handoff from local source notes, verifies it, and updates the canonical board. Keep four scoped skills: task intake, verification, session handoff and memory hygiene. Runtime memories, private work notes and outputs stay local and are ignored by Git.
3. **Guardrails:** test initialization, repeat refusal, spaces in paths, preview, missing-file diagnostics, ignored local data, safe source selection and local links. Run a native Hermes skill-discovery smoke test in an isolated home; the activation decision remains with the user. Run the portable tests and a redacted credential scan before publishing. Add a read-only GitHub Actions workflow separately once maintainer workflow permissions are available.
4. **Publish through review:** share as a PR first. Review GitHub checks before merge; tag a release only from the accepted commit. A future profile preset is optional; add one only if users need a reproducible persona/provider configuration. Keep gateways, cron jobs and remote integrations opt-in.

## Patterns checked

- [Official Hermes context files](https://hermes-agent.nousresearch.com/docs/user-guide/features/context-files), [project skills](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills#project-local-skills) and [built-in memory](https://hermes-agent.nousresearch.com/docs/user-guide/features/memory) define the native boundaries.
- [Hermes Starter](https://github.com/agent-montes/hermes-starter) demonstrates separation between public templates and private operations. [Appie Kit](https://github.com/hshalab/appie-kit) shows the convenience of a bootstrap flow; this project favors a smaller curated starter instead of a large skill catalog. No third-party skill content is copied.

## Audit 2 (December 2026) and 2.0.0

**Findings at `ed50458`:** no CI; three different author names and 19 of 25 skills pointing at the old repository name; descriptions without a "when to use" trigger; native discovery only in Hermes; the skill list duplicated in five places; no way to upgrade an existing workspace; workspace Git ignoring all memory, even in private repositories; about 9 MB of README images. Tests passed and all pinned catalog links resolved.

**Research:** Hermes scans both `.hermes/skills/` and `.agents/skills/` in a trusted project ([skills docs](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills)). Codex scans `.agents/skills/` from the working directory up to the repository root ([Codex skills](https://developers.openai.com/codex/skills)). Claude Code uses `.claude/skills/` and `CLAUDE.md`, which can import `AGENTS.md`. The [Agent Skills specification](https://agentskills.io/specification) asks descriptions to say what a skill does and when to use it, and keeps `SKILL.md` under 500 lines.

**Done in 2.0.0** (see [CHANGELOG](../CHANGELOG.md)): `.agents/skills/` layout, shipped `AGENTS.md` and `CLAUDE.md`, `--claude` mirror, `upgrade` with a hash manifest and 1.x support, stronger `doctor`, `check-skills`, CI on three operating systems, weekly link check, release zip on tags, `--track-memory`, rewritten descriptions, five deeper core skills, `workspace-company-brain`, WebP assets.

**Next candidates**
- Regenerate `assets/skills-stack.webp`; the artwork still says 25 skills.
- Verify `npx skills add aievolutionpl/agent-workspace` discovery; skills sit under `starter/`, so the CLI depends on its recursive fallback.
- Hermes `skills.write_approval` staging could become the review step for Dreaming proposals.
- Add a license file to `aievolutionpl/company-brain` so the catalog entry can state one.

## 2.1.0: ICM patterns

Reviewed [RinDig/icm-architect](https://github.com/RinDig/icm-architect) at `8bc2f56`. Adopted the parts that fit a project workspace: folder contracts with explicit inputs and a Do NOT load line, factory vs product, a machine-readable verdict line, the walk test as `tools/check.py`, generated indexes, and the Restructure mode as `workspace-restructure`. Left out: the full pipeline/context-map/system-map forms and quote checking (`quotes.py`), which suit dedicated workspaces better; the catalog links the original skill for those.
