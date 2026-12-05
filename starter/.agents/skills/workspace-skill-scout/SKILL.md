---
name: workspace-skill-scout
description: "Find, vet and trial one external skill from the pinned catalog on fictional data before using it. Use when no bundled skill fits the task."
license: MIT
metadata:
  author: AI Evolution Polska and contributors
  source: https://github.com/aievolutionpl/agent-workspace
---

# Skill scout

**Inputs:** The current bottleneck, the workspace skill map and `SKILL_CATALOG.md`.

Check `SKILL_MAP.md` first; a built-in skill wins if it covers the need. Otherwise pick one catalog entry for the bottleneck. Open its pinned `SKILL.md`, license and companion files at the same commit. List every command, network call, credential and permission it asks for. Run it once in a disposable copy on fictional data. Record the result, license and pinned commit in `learning/skill-trials.md`, then recommend keep, adapt or drop. Installing or trusting the skill stays a separate owner decision.

**Pre-flight:** One skill only, pinned commit recorded, license read, side effects listed, and the trial used no real accounts or private data.

Read the [worked example](references/example.md) before the first run.
