---
name: workspace-restructure
description: "Audit a messy folder, repo or vault and migrate it into the workspace layout with a reviewed move map, copy-verify-remove and a walk test. Use when bringing existing client files, notes or an old project into the workspace, or when a folder has grown without structure."
license: MIT
metadata:
  author: AI Evolution Polska and contributors
  source: https://github.com/aievolutionpl/agent-workspace
---

# Restructure an existing folder

The mess usually hides a real structure (a pipeline, a set of client records, a knowledge shelf). Extract it; don't impose a new one. Adapted from the Restructure mode of Interpretable Context Methodology ([icm-architect](https://github.com/RinDig/icm-architect), MIT).

## Steps

1. **Inventory, touch nothing.** List the tree with sizes and last-modified dates into `evidence/<task-id>/inventory.md`. No moves, renames or deletes in this pass.
2. **Find the repeating unit.** Ask the owner, or infer and confirm: what repeats here (a client, an episode, a report)? Where does work enter and leave?
3. **Classify every file** into one role:

   | Role | Goes to |
   | --- | --- |
   | Catalog (identity, routing) | `AGENTS.md` local conventions, a project `CONTEXT.md`, or a generated `_index.md` |
   | Contract (how a step works) | `projects/<id>/CONTEXT.md` from [the contract template](../../../templates/CONTEXT.md) |
   | Factory (stable: brand, voice, rules, schemas) | `projects/<id>/reference/`, or the company brain for client facts |
   | Product (one run's artifacts) | `output/<task-id>/` |
   | Fact or decision | `memory/FACTS.md` or `memory/DECISIONS.md` via `workspace-memory` |
   | Dead (stale, duplicate, superseded) | `local/_archive/`, never deleted, and only after step 4 finds no referrer |

4. **Find what points at each file before proposing a move.** Search links, `../` paths and scripts inside the tree, then ask the owner about outside consumers (other repos, automations, bookmarks, agent configs with hard-coded paths). A file with a live referrer stays put or moves with every referrer updated in the same change.
5. **Propose, then wait.** Write `evidence/<task-id>/move-map.md`: old path, new path, role, referrers found. Check case-folding collisions (`Context.md` vs `CONTEXT.md` overwrite each other on Windows and macOS) and list every hit. Nothing moves until the owner approves the map.
6. **Copy, verify, then remove.** Confirm the source is backed up or in Git. Copy to the new home, compare file count and hashes, then remove the original only with approval, leaving a pointer line where something referred to it.
7. **Walk test.** Run `python3 tools/check.py` (links and contract inputs must resolve), then read cold: from `AGENTS.md` plus two more files, can a new agent say where it is, what the current task is and what its status is? Record the result as line 1 of `evidence/<task-id>/verify.md`.

## Anti-patterns

- Creating empty folders for stages that don't exist yet. Three real ones beat seven imagined ones.
- Treating "nobody opened it in a year" as proof that nothing depends on it.
- Restating reference material inside contracts instead of linking to it.
- Building structure for something done twice. A saved prompt or one skill is often enough.

Read the [worked example](references/example.md) when running this workflow for the first time.
