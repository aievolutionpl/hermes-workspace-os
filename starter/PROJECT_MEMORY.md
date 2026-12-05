# Project memory / Pamięć projektu

**New chat, same project.** Keep enough evidence for the next agent to resume; don't preserve a transcript for its own sake. This is project memory, not your agent's profile memory or private user preferences.

## Put each item in one place

| Where | Keep | Do not keep |
| --- | --- | --- |
| `ACTIVE_CONTEXT.md` | Current outcome, blocker, exact next action and links | The full task board or session transcript |
| `TASKS.md` | Task ID, owner, status, next action and evidence link | Speculation presented as a completed task |
| `memory/FACTS.md` | Stable verified statements with source, date and scope | Temporary observations or personal preferences |
| `projects/<client>/brain/` | Client facts with status and sources, approved public claims, brand tokens (see `workspace-company-brain`) | A second copy in `memory/FACTS.md`; keep only a pointer line there |
| `projects/<id>/CONTEXT.md` | The project's contract: exact inputs (this run vs every run), Do NOT load, process, outputs, check | Facts, drafts or history; it routes, references hold the detail |
| `projects/<id>/reference/` | Stable material reused every run: voice, rules, brand, schemas | Run-specific drafts (those go to `output/<task-id>/`) |
| `memory/DECISIONS.md` | Who decided, why, date, alternatives, revisit trigger | Conclusions without authority or source |
| `memory/ACTIVITY.json` | Selected outcomes and evidence for local reports | Raw chat, account details or wholesale logs |
| `evidence/<task-id>/` | Public-safe check notes, command, outcome and artifact references | Secrets, account exports or private materials unless specifically approved and isolated |
| `learning/` | Suggested procedure changes, pending human review | Automatically applied profile or skill updates |

## Resume → finish → preserve

1. Read `ACTIVE_CONTEXT.md`, then the named task. Open just the linked facts, decisions and evidence. “Unknown” is valid when sources disagree.
2. Work inside the task scope. Verify the result and record the actual check. If a source conflicts with memory, keep the change pending until the owner resolves it; never rewrite a decision silently.
3. Update the board once. Give the next session one explicit next action. Promote stable facts and approved decisions only, and link evidence rather than pasting it.
4. Record a review-worthy event in `memory/ACTIVITY.json`. Use [the local reports](GUIDE.md) to summarize it; treat Dreaming as a proposal and approve changes separately.

**Przykład:** inny agent przejmuje fikcyjne wydarzenie. `ACTIVE_CONTEXT.md` wskazuje `EVENT-3` i polecenie „sprawdź dostępność wejścia”. Tablica zachowuje status i właściciela. `FACTS.md` podaje adres z potwierdzonym źródłem, a `DECISIONS.md` wyjaśnia, dlaczego zmieniono salę. Agent nie musi widzieć poprzedniej rozmowy.

See the [handoff template](templates/handoff.md) and the [skill map](SKILL_MAP.md). Do not upload another project’s memory to a model or remote tool. Git ignore rules do not restrict an agent’s filesystem access.
