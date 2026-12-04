# Skill map / Mapa skilli

Load one skill for the current bottleneck. Names are also directory names in `.hermes/skills/`. / Dobierz jeden skill do miejsca, w którym utknęła praca.

| Situation / Sytuacja | Skill | What it leaves behind / Wynik |
| --- | --- | --- |
| Vague brief / Niejasny brief | `workspace-intake` | Task with a testable definition of done |
| Several dependent steps / Kilka zależnych etapów | `workspace-plan` | Ordered checkpoints and a smallest useful slice |
| Claims need sources / Twierdzenia bez źródeł | `workspace-research` | Claim–source map with explicit gaps |
| Someone must repeat a process / Użytkownik ma odtworzyć proces | `workspace-docs` | Instructions with prerequisites and expected results |
| Change needs reviewing / Zmiany do przeglądu | `workspace-git-review` | Findings with file locations and verification scope |
| Before saying done / Zanim powiesz „gotowe” | `workspace-verify` | Checks tied to the actual artifact |
| Stop or transfer work / Przekazanie pracy | `workspace-handoff` | Resume point, evidence, and open questions |
| Multiple contributors / Kilku wykonawców | `workspace-coordinate` | Named owners with clean handoff boundaries |
| A project fact should survive / Trwały fakt projektu | `workspace-memory` | Source-backed update without session clutter |
| Daily or weekly summary / Raport dzienny lub tygodniowy | `workspace-report` | Outcome summary and next actions with evidence |
| Repeated friction / Powtarzający się problem | `workspace-dreaming` | One learning proposal or no change |
| A repeatable job might be automated / Kandydat na automat | `workspace-automation-plan` | Preview, permission/delivery plan and stop criteria |

**Combine / Połącz:** intake → plan → verify → handoff for a build; research → docs → verify for a guide; report → dreaming → human review for improving the workspace. Don’t load all bundles into every session.

For extra skills, browse [Hermes Skills Hub](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills#skills-hub) and use the public repo’s upstream catalog. Inspect the exact files, prerequisites and permission needs before installing anything; avoid duplicating a workspace role unless you want the upstream variant.
