<p align="center">
  <img src="assets/workspace-banner.png" alt="Agent Workspace — nowy czat, ten sam projekt" width="100%">
</p>

<h1 align="center">Agent Workspace</h1>

<p align="center">
  <b>Nowy czat. Ten sam projekt.</b><br>
  Folder, który agent AI podejmie jutro — z briefem, ostatnią decyzją i następnym krokiem.
</p>

<p align="center">
  <img alt="25 skilli" src="https://img.shields.io/badge/skille-25-c6f432?style=flat-square&labelColor=0f3b46">
  <img alt="Hermes, Codex, Claude Code albo czat" src="https://img.shields.io/badge/agenci-Hermes%20·%20Codex%20·%20Claude%20Code%20·%20czat-c6f432?style=flat-square&labelColor=0f3b46">
  <img alt="Zero zależności" src="https://img.shields.io/badge/zależności-zero-c6f432?style=flat-square&labelColor=0f3b46">
  <img alt="Licencja MIT" src="https://img.shields.io/badge/licencja-MIT-c6f432?style=flat-square&labelColor=0f3b46">
</p>

<p align="center">
  <a href="README.md">🇬🇧 English</a> ·
  <a href="#-szybki-start">⚡ Szybki start</a> ·
  <a href="#-co-agent-ma-przeczytać">🧭 Kolejność czytania</a> ·
  <a href="#-25-skilli">🧰 Skille</a> ·
  <a href="SECURITY.md">🔒 Bezpieczeństwo</a>
</p>

---

## 🤔 Po co

Każdy nowy czat zapomina. Tłumaczysz brief od nowa, agent znów pyta, co ustalono, a wczorajsze dowody giną w historii rozmowy.

Agent Workspace to struktura, na której codziennie pracujemy z [Hermesem](https://hermes-agent.nousresearch.com/), przerobiona na publiczny starter. **Jedna zasada: każda informacja ma dokładnie jedno miejsce.** Nowy agent czyta krótki punkt wejścia, otwiera wskazane zadanie i pracuje dalej.

<p align="center">
  <img src="assets/workspace-anatomy.png" alt="Anatomia workspace’u agenta: pamięć, skille, projekty, dowody, raporty i procedury wokół jednego agenta" width="88%">
</p>

## ⚡ Szybki start

```bash
git clone https://github.com/aievolutionpl/agent-workspace.git
cd agent-workspace
python3 workspace.py init ../my-agent-workspace     # --no-git = zwykły folder
python3 workspace.py doctor ../my-agent-workspace
```

**Wymagania:** Python 3.10+. Git tylko do klonowania i natywnego wykrywania skilli w Hermesie. Bez kluczy API, bez paczek, bez połączeń sieciowych podczas instalacji.

Otwórz `START_HERE.md` w nowym folderze i podłącz agenta:

| Twój agent | Jak się podłącza |
| --- | --- |
| 🪽 **Hermes** | Przejrzyj `.hermes/skills/`, potem `hermes skills trust` w nowym katalogu (`hermes skills untrust` cofa zgodę). |
| 🛠️ **Codex · Claude Code · Cursor · OpenCode** | Otwórz folder i wklej prompt z [BOOTSTRAP](starter/BOOTSTRAP.md). |
| 💬 **Sam czat** | `python3 workspace.py bootstrap --skill workspace-reels` → wklej wynik razem z briefem. Pliki zapisujesz sam. |

## 🧭 Co agent ma przeczytać?

Prosto z naszego vaulta: **nie czytaj wszystkiego — odpowiedz na pytanie i otwórz tylko to, czego wymaga.** To samo drzewo jest w `START_HERE.md` każdego workspace’u.

```text
Nowa sesja?
  → ACTIVE_CONTEXT.md        co się dzieje teraz + jeden następny krok
  → TASKS.md                 status, właściciel, link do dowodu

Potrzebny potwierdzony fakt?
  → memory/FACTS.md          źródło, data, zakres

Dlaczego tak zdecydowano?
  → memory/DECISIONS.md      kto, dlaczego, alternatywy, kiedy wrócić

Czy to naprawdę gotowe?
  → evidence/<task-id>/      prawdziwa kontrola, nie jej streszczenie

Zaczynasz pracę?
  → SKILL_MAP.md             JEDEN skill na obecne wąskie gardło

Kończysz?
  → raz zaktualizuj TASKS.md → utrwal fakty → zostaw jeden następny krok
```

## 🔁 Cykl pracy

```mermaid
flowchart LR
  A[📥 Brief] --> B[🔨 Wykonanie]
  B --> C[✅ Weryfikacja]
  C --> D[🤝 Przekazanie]
  D --> E[📊 Przegląd]
  E -. Dreaming proponuje .-> F[💡 Lepszy skill]
  F -. Ty zatwierdzasz .-> B
```

<p align="center">
  <img src="assets/first-task-flow.png" alt="Od briefu do lepszej pracy: brief, wykonanie, weryfikacja, przekazanie, przegląd" width="70%">
</p>

Raporty dzienne i tygodniowe czytają lokalny dziennik. **Dreaming** wyłapuje lekcje powtarzające się w różnych zadaniach i proponuje jedną zmianę — nigdy sam nie zmienia pamięci ani skilli. Polecenia i dane demo: [GUIDE](starter/GUIDE.md).

## 🧰 25 skilli

<p align="center">
  <img src="assets/skills-stack.png" alt="Skille warstwowo: 25 wbudowanych w rdzeniu, 50 podlinkowanych wokół" width="80%">
</p>

Załaduj **jeden** na obecne wąskie gardło. Pełna tabela z wynikami: [SKILL_MAP](starter/SKILL_MAP.md).

| 🎨 Tworzenie | 📣 Wzrost | 🧱 Prowadzenie projektu | 🤖 Agenci i nauka |
| --- | --- | --- | --- |
| `workspace-design` | `workspace-marketing` | `workspace-intake` | `workspace-codex-cli` |
| `workspace-build` | `workspace-reels` | `workspace-plan` | `workspace-agent-cli` |
| `workspace-docs` | `workspace-meta-ads` | `workspace-research` | `workspace-continuity` |
| `workspace-step-beyond` | `workspace-seo` | `workspace-verify` | `workspace-coordinate` |
| `workspace-knowledge` | `workspace-grill` | `workspace-git-review` | `workspace-memory` |
|  |  | `workspace-handoff` | `workspace-report` |
|  |  | `workspace-automation-plan` | `workspace-dreaming` |
|  |  |  | `workspace-skill-scout` |

**Gotowe ścieżki:** design → build → verify (strona) · marketing → reels → verify (rolki) · marketing → meta-ads → evidence (test reklamy) · seo → build → verify (poprawka SEO).

Każdy skill jest autorski, na licencji MIT i ma fikcyjny przykład. Potrzebujesz więcej? [Przypięty katalog](starter/SKILL_CATALOG.md) linkuje **50 zewnętrznych skilli** w konkretnych commitach — Remotion, Hyperframes, Impeccable, Superpowers, paczki marketingowe i SEO oraz naszą skrzynkę: notatki Obsidian, zestaw inżynierski Matta Pococka, Archify, sterowanie przeglądarką, Last 30 days i więcej. `workspace-skill-scout` sprawdzi jeden, zanim go użyjesz. Nic nie instaluje się samo.

## 🧠 Pamięć, która przetrwa nowy czat

<p align="center">
  <img src="assets/workspace-map.png" alt="Co agent zachowuje: kontekst, zadania, fakty, decyzje, dowody" width="70%">
</p>

| Miejsce | Trzyma | Nigdy nie trzyma |
| --- | --- | --- |
| `ACTIVE_CONTEXT.md` | Bieżący cel, blokadę, następny krok | Całej tablicy zadań |
| `TASKS.md` | ID, właściciela, status, link do dowodu | Domysłów oznaczonych jako gotowe |
| `memory/FACTS.md` | Potwierdzone fakty ze źródłem | Chwilowych obserwacji |
| `memory/DECISIONS.md` | Kto, dlaczego, kiedy wrócić | Wniosków bez decydenta |
| `evidence/<task-id>/` | Prawdziwą kontrolę i jej wynik | Sekretów i eksportów kont |
| `learning/` | Propozycje do Twojej oceny | Zmian wprowadzanych automatycznie |

Przewodnik: [PROJECT_MEMORY](starter/PROJECT_MEMORY.md). Pamięć projektu jest oddzielna od pamięci profilu agenta.

## 🎯 Sprawdź w dwie minuty

Uruchom agenta w nowym katalogu i wklej prompt z [fikcyjnego briefu ogrodu](starter/examples/community-garden/brief.md). Dobry przebieg zapisze `output/garden-handoff.md`, zaktualizuje `TASKS.md` i **zostawi otwarty dyżur podlewania** zamiast wymyślać wolontariusza. Porównaj z [przykładową notatką](starter/examples/community-garden/expected-handoff.md).

## 🔒 Czego nigdy nie robi

Nie kopiuje profilu ani kluczy, nie instaluje zależności ani zewnętrznych skilli. Żadnych cronów, gatewayów, publikacji, wydatków reklamowych ani dostępu do kont. Notatki i wyniki są domyślnie ignorowane przez Git — to ochrona przed przypadkiem, nie kontrola dostępu. Chcesz automatycznie ładowanych reguł? Napisz własny `AGENTS.md`. Więcej w [SECURITY](SECURITY.md).

## 🧪 Współtworzenie

```bash
python3 workspace.py init ../preview --dry-run
python3 -m unittest discover -s tests -v
```

`init` nie nadpisuje istniejących folderów; `doctor` sprawdza strukturę, nie model. Zobacz [zasady współpracy](CONTRIBUTING.md) i [plan rozwoju](docs/audit-and-roadmap.md).

---

<p align="center">
  <b>Twój agent nie powinien co rano zaczynać od zera.</b><br>
  Jeśli oszczędziło Ci to choć jedno tłumaczenie od nowa — daj ⭐ i podeślij komuś, kto buduje z agentami.<br><br>
  <sub>Tworzone otwarcie przez <a href="https://www.aievolutionpolska.pl/">AI Evolution Polska</a> · <a href="LICENSE">MIT</a> · Niezależny projekt społeczności, niepowiązany z Nous Research</sub>
</p>
