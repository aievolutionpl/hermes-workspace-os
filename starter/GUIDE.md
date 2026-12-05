# Run the workspace / Jak korzystać z workspace’u

## Daily loop / Na co dzień

1. **Resume.** Read `ACTIVE_CONTEXT.md` then the relevant item in `TASKS.md`. Use the [skill router](ROUTER.md) to recommend the next skill; load only the skill that fits the current bottleneck. / Wznów od kontekstu i jednej karty; dobierz skill do następnej czynności.
2. **Deliver.** Put the result in `output/` and record how you checked it in a short note under `evidence/`. Link both from the task; distinguish checked results from drafts. / Zapisz wynik i dowód sprawdzenia, a na tablicy zostaw linki.
3. **Close.** Update the task once; leave the next action in `ACTIVE_CONTEXT.md`. Log a structured activity entry only if you want it included in reports. / Zaktualizuj zadanie i podaj pierwszy kolejny krok. Dodaj wpis do dziennika, jeśli ma trafić do raportu.

## Memory layers / Warstwy pamięci

| Need / Pytanie | Canonical home / Gdzie zapisać |
| --- | --- |
| What now? / Co teraz? | `ACTIVE_CONTEXT.md` — just the current handoff, not a diary. |
| Is this work complete? / Czy zadanie gotowe? | `TASKS.md` — authoritative current task status and evidence pointer. |
| What do we know? / Co wiemy? | `memory/FACTS.md` — confirmed project facts with evidence and review date. |
| Why this choice? / Dlaczego ten wybór? | `memory/DECISIONS.md` — dated decision and when to reconsider it. |
| What happened? / Co się wydarzyło? | `memory/ACTIVITY.json` — selected historical snapshots, not another live board. |
| How do we do this again? / Jak to powtórzyć? | A reviewed `SKILL.md` — reusable procedure, not session history. |

Hermes profile memory is separate. These files are opened explicitly, not injected into every session. Start without a second memory provider. For multi-agent work, let one writer update each record; others return pointers and proposed changes. Never share a Hermes home as a coordination mechanism. / Pamięć profilu to osobna warstwa. Zacznij od plików, nie od drugiej bazy. Dla każdego rekordu wyznacz jednego autora.

## Reports and Dreaming / Raporty i Dreaming

From the generated workspace, run the fictional exercise first:

```bash
python3 tools/review.py daily --demo --through 2030-04-07
python3 tools/review.py weekly --demo --through 2030-04-07
python3 tools/review.py dreaming --demo --through 2030-04-07
```

Daily should show `GARDEN-2` and `LIBRARY-1`. Weekly should show three distinct tasks, with `GARDEN-1` as `done`, not `blocked`. Dreaming should surface `verify-owner` only, with two distinct evidence files. All data is fictional. / Sprawdź, czy raport tygodniowy nie liczy starej blokady i czy Dreaming pokazuje tylko powtarzalny wzorzec.

For real work, read [the journal format](templates/activity.md) and add an entry with a local evidence note. Run `python3 tools/review.py daily`, `python3 tools/review.py weekly`, or `python3 tools/review.py dreaming` from the workspace. No credentials, network, scheduling, or Hermes process is needed. All three commands print to the terminal; none edits the workspace. They use the local date unless you specify `--through`. Windows are inclusive calendar days (1, 7 or 30); reports use the latest entry **in the window**, not the live board. Evidence paths must exist, but their contents are not verified by the tool. For an audience-ready summary, use the [report template](templates/report.md).

Once a week, run a Dreaming pass: inspect the cited notes, check for duplicates or contradictory evidence, select at most one change, then draft a [learning proposal](templates/learning-proposal.md) under `learning/`. The owner reviews it before anything is promoted to facts, decisions, or skills. No evidence → no proposed rule. On later runs, check already accepted or parked proposals so the same candidate is not sent back as new. / Dreaming **proponuje**, nie nadpisuje; nie czyta historii czatów ani ustawień profilu.

## Optional connections / Opcjonalne integracje

| When you need it / Potrzeba | Suggested next step / Następny krok |
| --- | --- |
| Browse this project like a vault | Open this workspace folder in Obsidian as an ordinary Markdown vault; links and files still work without it. |
| Several agents working on separate tasks | Use the coordinate skill first. Consider [Hermes Kanban](https://hermes-agent.nousresearch.com/docs/user-guide/features/kanban) once ownership and handoff are working. Pick one live status board. |
| Approved scheduled reporting | Start with the automation-plan skill. See [Hermes Cron](https://hermes-agent.nousresearch.com/docs/user-guide/features/cron) only after a manual preview, declared inputs, local delivery and a pause/rollback plan. |
| Additional skills | Use the [skill map](SKILL_MAP.md) to select project skills and find official sources. Keep upstream installs outside the starter’s default path. |

A real connector may introduce authentication, costs and data sharing. Evaluate it in a disposable, scoped environment first. Project-file instructions do not sandbox the agent. / Integracje nie są konfigurowane przez starter; pliki projektu nie są sandboxem.
