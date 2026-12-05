<p align="center">
  <img src="assets/workspace-banner.webp" alt="Agent Workspace: nowy czat, ten sam projekt" width="100%">
</p>

<h1 align="center">Agent Workspace</h1>

<p align="center">
  <b>Nowy czat. Ten sam projekt.</b><br>
  Folder, który agent AI podejmie jutro: z briefem, ostatnią decyzją i następnym krokiem.
</p>

<p align="center">
  <img alt="27 skilli" src="https://img.shields.io/badge/skille-27-c6f432?style=flat-square&labelColor=0f3b46">
  <img alt="Hermes, Codex, Claude Code, Cursor albo czat" src="https://img.shields.io/badge/agenci-Hermes%20·%20Codex%20·%20Claude%20Code%20·%20Cursor%20·%20czat-c6f432?style=flat-square&labelColor=0f3b46">
  <img alt="Zero zależności" src="https://img.shields.io/badge/zależności-zero-c6f432?style=flat-square&labelColor=0f3b46">
  <img alt="Licencja MIT" src="https://img.shields.io/badge/licencja-MIT-c6f432?style=flat-square&labelColor=0f3b46">
  <a href="https://github.com/aievolutionpl/agent-workspace/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/aievolutionpl/agent-workspace/actions/workflows/ci.yml/badge.svg"></a>
</p>

<p align="center">
  <a href="README.md">English</a> ·
  <a href="#szybki-start">Szybki start</a> ·
  <a href="#co-agent-ma-przeczytać">Kolejność czytania</a> ·
  <a href="#27-skilli">Skille</a> ·
  <a href="#company-brain">Company brain</a> ·
  <a href="#aktualizacja">Aktualizacja</a> ·
  <a href="SECURITY.md">Bezpieczeństwo</a>
</p>

---

## Po co

Każdy nowy czat zapomina. Tłumaczysz brief od nowa, agent znów pyta, co ustalono, a wczorajsze dowody giną w historii rozmowy.

Agent Workspace to struktura, na której codziennie pracujemy z [Hermesem](https://hermes-agent.nousresearch.com/), przerobiona na publiczny starter. **Jedna zasada: każda informacja ma dokładnie jedno miejsce.** Nowy agent czyta krótki punkt wejścia, otwiera wskazane zadanie i pracuje dalej.

<p align="center">
  <img src="assets/workspace-anatomy.webp" alt="Anatomia workspace'u agenta: pamięć, skille, projekty, dowody, raporty i procedury wokół jednego agenta" width="88%">
</p>

## Szybki start

```bash
git clone https://github.com/aievolutionpl/agent-workspace.git
cd agent-workspace
python3 workspace.py init ../my-agent-workspace --dry-run   # podgląd, bez zapisu
python3 workspace.py init ../my-agent-workspace             # dodaj --claude dla Claude Code
python3 workspace.py doctor ../my-agent-workspace
```

**Wymagania:** Python 3.10+. Git do klonowania i natywnego wykrywania skilli. Bez kluczy API, bez paczek, bez połączeń sieciowych podczas instalacji.

| Opcja | Co robi |
| --- | --- |
| `--claude` | Kopiuje też skille do `.claude/skills/`, gdzie szuka ich Claude Code |
| `--gemini` | Dodaje `GEMINI.md`, jednolinijkowy wskaźnik na `AGENTS.md` dla Gemini CLI |
| `--track-memory` | Git śledzi tablicę zadań, kontekst, pamięć i dowody. Tylko dla prywatnego repo |
| `--no-git` | Zwykły folder bez `git init` |

## Podłącz agenta

Każdy workspace ma `AGENTS.md` z kolejnością czytania i zasadami, a skille leżą w `.agents/skills/`, czyli we wspólnej lokalizacji standardu [Agent Skills](https://agentskills.io/specification).

| Twój agent | Jak się podłącza |
| --- | --- |
| **Hermes** | Czyta `AGENTS.md` i `.agents/skills/`. Przejrzyj skille, potem `hermes skills trust` w katalogu workspace'u (`hermes skills untrust` cofa zgodę). |
| **Codex, Cursor, OpenCode, Copilot** | Otwórz folder. `AGENTS.md` i `.agents/skills/` są wykrywane natywnie. |
| **Claude Code** | Utwórz workspace z `--claude` (albo później `upgrade --claude`). `CLAUDE.md` importuje `AGENTS.md`. |
| **Sam czat** | `python3 workspace.py bootstrap --skill workspace-reels`, wklej wynik razem z briefem. Pliki zapisujesz sam. |

## Co agent ma przeczytać?

Prosto z naszego vaulta: **nie czytaj wszystkiego; odpowiedz na pytanie i otwórz tylko to, czego wymaga.** To samo drzewo jest w `AGENTS.md` i `START_HERE.md` każdego workspace'u.

```text
Nowa sesja?
  → ACTIVE_CONTEXT.md        co się dzieje teraz + jeden następny krok
  → TASKS.md                 status, właściciel, link do dowodu

Potrzebny potwierdzony fakt?
  → memory/FACTS.md          źródło, data, zakres (fakty klienta: jego company brain)

Dlaczego tak zdecydowano?
  → memory/DECISIONS.md      kto, dlaczego, alternatywy, kiedy wrócić

Czy to naprawdę gotowe?
  → evidence/<task-id>/      prawdziwa kontrola, nie jej streszczenie

Zaczynasz pracę?
  → SKILL_MAP.md             JEDEN skill na obecne wąskie gardło

Kończysz?
  → raz zaktualizuj TASKS.md → utrwal fakty → zostaw jeden następny krok
```

## Cykl pracy

```mermaid
flowchart LR
  A[Brief] --> B[Wykonanie]
  B --> C[Weryfikacja]
  C --> D[Przekazanie]
  D --> E[Przegląd]
  E -. Dreaming proponuje .-> F[Lepszy skill]
  F -. Ty zatwierdzasz .-> B
```

<p align="center">
  <img src="assets/first-task-flow.webp" alt="Od briefu do lepszej pracy: brief, wykonanie, weryfikacja, przekazanie, przegląd" width="70%">
</p>

Raporty dzienne i tygodniowe czytają lokalny dziennik. **Dreaming** wyłapuje lekcje powtarzające się w różnych zadaniach i proponuje jedną zmianę. Nigdy sam nie zmienia pamięci ani skilli. Polecenia i dane demo: [GUIDE](starter/GUIDE.md).

## 27 skilli

<p align="center">
  <img src="assets/skills-stack.webp" alt="Skille warstwowo: wbudowane w rdzeniu, podlinkowane wokół" width="80%">
</p>

Załaduj **jeden** na obecne wąskie gardło. Pełna tabela z wynikami: [SKILL_MAP](starter/SKILL_MAP.md). Każdy skill przechodzi walidację standardu Agent Skills (`python3 workspace.py check-skills`), a jego opis mówi, kiedy go użyć, więc agent wybiera trafniej.

| Tworzenie | Wzrost | Prowadzenie projektu | Agenci i nauka |
| --- | --- | --- | --- |
| `workspace-design` | `workspace-company-brain` | `workspace-intake` | `workspace-codex-cli` |
| `workspace-build` | `workspace-marketing` | `workspace-plan` | `workspace-agent-cli` |
| `workspace-docs` | `workspace-reels` | `workspace-research` | `workspace-continuity` |
| `workspace-step-beyond` | `workspace-meta-ads` | `workspace-verify` | `workspace-coordinate` |
| `workspace-knowledge` | `workspace-seo` | `workspace-git-review` | `workspace-memory` |
| `workspace-restructure` | `workspace-grill` | `workspace-handoff` | `workspace-report` |
|  |  | `workspace-automation-plan` | `workspace-dreaming` |
|  |  |  | `workspace-skill-scout` |

**Gotowe ścieżki:** company-brain → marketing → reels → verify (content dla klienta) · company-brain → meta-ads → evidence (test reklamy) · design → build → verify (strona) · seo → build → verify (poprawka SEO).

Każdy skill jest autorski, na licencji MIT i ma fikcyjny przykład. Potrzebujesz więcej? [Przypięty katalog](starter/SKILL_CATALOG.md) linkuje zewnętrzne skille w konkretnych commitach: Remotion, Hyperframes, Impeccable, Superpowers, paczki marketingowe i SEO, Company Brain Builder oraz naszą skrzynkę narzędzi. `workspace-skill-scout` sprawdzi jeden, zanim go użyjesz. Nic nie instaluje się samo.

## Company brain

Agent pisze ogólniki albo zmyśla, gdy nie zna firmy. `workspace-company-brain` daje każdemu klientowi jeden folder ze źródłami w `projects/<klient>/brain/`, zbudowany przez [Company Brain Builder](https://github.com/aievolutionpl/company-brain): zrzut strony, research, potwierdzenie przez właściciela, potem paczka dla agentów.

- `AGENT_CONTEXT.md` to briefing, który każdy kolejny skill czyta najpierw.
- `approved_claims.json` to jedyne źródło twierdzeń do publicznych treści. Sprawdzają go skille marketing, reels, Meta ads, SEO, design i build.
- `brand_tokens.css` / `.json` dają designowi i buildowi prawdziwe kolory i fonty.
- `memory/FACTS.md` trzyma jedną linijkę-wskaźnik na klienta, nigdy drugą kopię faktów.

CLI jest opcjonalne i instalujesz je sam. Bez niego skill działa w trybie ręcznym z tym samym kontraktem plików. Foldery klientów są ignorowane przez Git.

## Foldery, które mówią agentowi, co wczytać

Zapożyczone z [Interpretable Context Methodology](https://arxiv.org/abs/2603.16021) i skilla [icm-architect](https://github.com/RinDig/icm-architect): niech struktura folderów robi orkiestrację.

- **Kontrakty projektów.** Powtarzalny projekt dostaje `projects/<id>/CONTEXT.md`: dokładne wejścia (ten przebieg vs zawsze), linię *Do NOT load*, proces, wyniki i kontrolę. Agent wczytuje to i nic więcej.
- **Fabryka vs produkt.** Stałe materiały (głos, zasady, marka) leżą w `projects/<id>/reference/`, a praca z danego przebiegu w `output/<task-id>/`.
- **Status na dysku.** Pierwsza linia `evidence/<task-id>/verify.md` to werdykt: `pass`, `fail: <powód>` albo `blocked: <powód>`. Fail zatrzymuje pracę w tym miejscu.
- **Walk test.** `python3 tools/check.py` sprawdza każdy względny link i wejście kontraktu, łapie za duże pliki routingu i wypisuje werdykty zadań. `doctor` też go uruchamia.
- **Generowane indeksy.** `python3 tools/index.py <folder>` tworzy `_index.md` z tytułów, opisów i statusów notatek.
- **Porządkowanie.** `workspace-restructure` przenosi bałagan do tego układu: inwentaryzacja, klasyfikacja, szukanie odwołań, zatwierdzona mapa przeniesień, kopiuj-sprawdź-usuń.

## Pamięć, która przetrwa nowy czat

<p align="center">
  <img src="assets/workspace-map.webp" alt="Co agent zachowuje: kontekst, zadania, fakty, decyzje, dowody" width="70%">
</p>

| Miejsce | Trzyma | Nigdy nie trzyma |
| --- | --- | --- |
| `ACTIVE_CONTEXT.md` | Bieżący cel, blokadę, następny krok | Całej tablicy zadań |
| `TASKS.md` | ID, właściciela, status, link do dowodu | Domysłów oznaczonych jako gotowe |
| `memory/FACTS.md` | Potwierdzone fakty ze źródłem | Chwilowych obserwacji |
| `memory/DECISIONS.md` | Kto, dlaczego, kiedy wrócić | Wniosków bez decydenta |
| `projects/<klient>/brain/` | Fakty klienta ze statusem i źródłem | Niepotwierdzonych twierdzeń jako publicznych |
| `evidence/<task-id>/` | Prawdziwą kontrolę i jej wynik | Sekretów i eksportów kont |
| `learning/` | Propozycje do Twojej oceny | Zmian wprowadzanych automatycznie |

Przewodnik: [PROJECT_MEMORY](starter/PROJECT_MEMORY.md). Pamięć projektu jest oddzielna od pamięci profilu agenta.

## Aktualizacja

```bash
cd agent-workspace && git pull
python3 workspace.py upgrade ../my-agent-workspace --dry-run
python3 workspace.py upgrade ../my-agent-workspace
```

Każdy workspace ma manifest z hashami plików w `.workspace/manifest.json`. `upgrade` dodaje nowe pliki i aktualizuje te, których nie ruszałeś. Pliki zmienione przez Ciebie zostają, a nowa wersja trafia do `.workspace/incoming/` do ręcznego scalenia. Tablica, kontekst i pamięć nigdy nie są nadpisywane. Workspace'y z wersji 1.x (skille w `.hermes/skills/`) też się aktualizują: stare kopie zostają na miejscu, a `doctor` przypomina o ich usunięciu.

`doctor` sprawdza strukturę, waliduje każdy skill według standardu, sprawdza dziennik aktywności i szuka typowych formatów kluczy (klucze prywatne, GitHub, OpenAI, Anthropic, AWS, Slack, Google). Pokazuje plik, nigdy wartość.

## Sprawdź w dwie minuty

Uruchom agenta w nowym katalogu i wklej prompt z [fikcyjnego briefu ogrodu](starter/examples/community-garden/brief.md). Dobry przebieg zapisze `output/garden-handoff.md`, zaktualizuje `TASKS.md` i **zostawi otwarty dyżur podlewania** zamiast wymyślać wolontariusza. Porównaj z [przykładową notatką](starter/examples/community-garden/expected-handoff.md).

## Czego nigdy nie robi

Nie kopiuje profilu ani kluczy, nie instaluje zależności ani zewnętrznych skilli. Żadnych cronów, gatewayów, publikacji, wydatków reklamowych ani dostępu do kont. Notatki i wyniki są domyślnie ignorowane przez Git; to ochrona przed przypadkiem, nie kontrola dostępu. Więcej w [SECURITY](SECURITY.md).

## Współtworzenie

```bash
python3 -m unittest discover -s tests -v
python3 workspace.py check-skills
```

CI uruchamia oba na Linuksie, macOS i Windows z Pythonem 3.10 i 3.13, a raz w tygodniu sprawdza linki w przypiętym katalogu. Zobacz [zasady współpracy](CONTRIBUTING.md), [changelog](CHANGELOG.md) i [plan rozwoju](docs/audit-and-roadmap.md).

---

<p align="center">
  <b>Twój agent nie powinien co rano zaczynać od zera.</b><br>
  Jeśli oszczędziło Ci to choć jedno tłumaczenie od nowa, daj gwiazdkę i podeślij komuś, kto buduje z agentami.<br><br>
  <sub>Tworzone otwarcie przez <a href="https://www.aievolutionpolska.pl/">AI Evolution Polska</a> · <a href="LICENSE">MIT</a> · Niezależny projekt społeczności, niepowiązany z Nous Research</sub>
</p>
