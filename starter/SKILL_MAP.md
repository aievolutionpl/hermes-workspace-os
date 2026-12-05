# Skill map / Mapa skilli

Use the [router](ROUTER.md) for a meaningful task, then load one skill for the current bottleneck. Names are also directory names in `.agents/skills/` (and `.claude/skills/` when created with `--claude`). / Dobierz jeden skill do miejsca, w którym utknęła praca.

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
| Visual direction / Kierunek wizualny | `workspace-design` | Design spec and review checklist |
| Campaign or offer / Kampania lub oferta | `workspace-marketing` | Message map, channel plan and success measures |
| Vertical clips / Rolki | `workspace-reels` | Timed script, shot list, captions and export checks |
| Real client, branded work / Praca dla prawdziwej firmy | `workspace-company-brain` | Source-backed client facts, approved claims and brand tokens |
| Facebook and Instagram ads / Reklamy Meta | `workspace-meta-ads` | Creative variants, measurement and launch checklist; no spend |
| Search visibility / Widoczność w wyszukiwarkach | `workspace-seo` | Evidence-led findings and a prioritized backlog |
| Working feature / Działająca funkcja | `workspace-build` | Small implementation and reproducible checks |
| One useful extra / Jeden wartościowy dodatek | `workspace-step-beyond` | Reversible improvement after the main deliverable |
| Coding review / Przegląd kodu | `workspace-codex-cli` | Scoped Codex CLI run with independent checks |
| Choose a worker / Wybór narzędzia | `workspace-agent-cli` | Bounded task for Claude Code, OpenCode or another CLI |
| New session or agent / Nowa sesja lub agent | `workspace-continuity` | Clear owner, evidence and next action |
| Missing a skill / Brakuje skilla | `workspace-skill-scout` | One vetted catalog skill, trialled on fictional data |
| Risky plan / Ryzykowny plan | `workspace-grill` | Answered questions, tracked gaps, clear done state |
| Messy existing folder / Bałagan w istniejącym folderze | `workspace-restructure` | Approved move map, migrated files, passing walk test |
| Scattered notes / Rozrzucone notatki | `workspace-knowledge` | Linked, sourced notes and an index |
| Text sounds generic / Tekst brzmi sztucznie | `workspace-humanizer` | Natural draft with factual fidelity |
| Improve existing work / Ulepsz projekt | `workspace-improve` | Evidence-backed backlog and first safe slice |
| Advertising visuals / Grafiki reklamowe | `workspace-ad-creative` | Concepts, exact copy and render-ready prompts |
| Organic posts / Posty i karuzele | `workspace-social-content` | Channel-specific copy and slide briefs |
| Review rendered visuals / Kontrola grafik | `workspace-visual-qa` | Located findings, fixes and verdict |
| Channel results / Wyniki kampanii | `workspace-campaign-measurement` | Comparable KPI totals, tracking gaps and a decision |
| Failing build or test job / Awaria CI | `workspace-ci-triage` | Failed step, cause, verification command and runner status |
| Competing tasks / Priorytety backlogu | `workspace-backlog-triage` | Ranked task IDs, dependencies and next action |
| Choose next skill / Dobór skilla | `workspace-router` | One next skill and an advisory route |

**Combine / Połącz:** intake → plan → verify → handoff for a build; research → docs → verify for a guide; report → dreaming → human review for improving the workspace. Don’t load all bundles into every session.

**Production routes / Ścieżki produkcyjne:** company-brain → marketing → reels → verify for client content; company-brain → Meta Ads → evidence for a client ad test; design → build → verify for a site; marketing → reels → verify for organic video; marketing → Meta Ads → evidence for an ad experiment; SEO → build → verify for a search fix. Step Beyond is optional and comes after the primary deliverable.

For extra skills, browse the [pinned upstream catalog](SKILL_CATALOG.md). Inspect exact files, prerequisites and permissions before installing anything. Read [how to connect your agent](BOOTSTRAP.md) for a native or manual entry point.
