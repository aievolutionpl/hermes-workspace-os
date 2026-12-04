![Agent Workspace — gotowy katalog do pracy z Hermes Agent](assets/workspace-banner.png)

# Agent Workspace

**Gotowy workspace dla agentów AI, z natywną obsługą Hermesa.** Dostajesz 22 skille, tablicę zadań i osobne miejsca na fakty, decyzje oraz dowody. Raporty porządkują postęp, a Dreaming wskazuje powtarzające się problemy, które warto zamienić w lepsze procedury.

[English README](README.md) · [Audyt i plan](docs/audit-and-roadmap.md) · [Granice bezpieczeństwa](SECURITY.md)

## Szybki start

Potrzebujesz **Pythona 3.10+**. **Git** jest potrzebny do sklonowania repozytorium i natywnego wykrywania skilli przez Hermesa. Do zwykłego folderu pobierz ZIP i użyj `--no-git`. Instalator nie wymaga klucza ani dodatkowych paczek Pythona. [Konfiguracja Hermesa](https://hermes-agent.nousresearch.com/docs/getting-started/quickstart) jest osobna.

```bash
git clone https://github.com/aievolutionpl/agent-workspace.git
cd agent-workspace
python3 workspace.py init ../my-agent-workspace
cd ../my-agent-workspace
```

Otwórz `START_HERE.md`. Jeśli chcesz włączyć skille projektowe, przejrzyj `.hermes/skills/` i wpisz `hermes skills trust` **w nowym katalogu**. Cofniesz zgodę poleceniem `hermes skills untrust`. Bez nadawania zaufania możesz poprosić agenta o odczyt lokalnych plików `SKILL.md`.

## Podłącz agenta

- **Hermes:** opcjonalne natywne wykrywanie skilli w utworzonym projekcie Git.
- **Codex, Claude Code, Cursor i inni agenci z dostępem do plików:** otwórz nowy folder i wklej prompt z [BOOTSTRAP](starter/BOOTSTRAP.md). Agent czyta wskazane instrukcje Markdown.
- **Sam czat:** z repo uruchom `python3 workspace.py bootstrap --skill workspace-reels`. Wklej wynik i brief, a pliki zapisz samodzielnie.

Użyj `--no-git` z `init` i `doctor`, jeśli chcesz sam folder bez Git. Instalator tworzy `projects/`, `output/`, `evidence/`, `reports/`, `learning/` i `local/`. Natywne narzędzia i uprawnienia zależą od agenta.

## Pamięć, która działa po zmianie czatu

[Przewodnik pamięci](starter/PROJECT_MEMORY.md) pokazuje, gdzie zapisać następny krok, fakty, decyzje i dowody. Nowy agent odczytuje wskazane pliki zamiast prosić o całą historię. Do przekazania pracy służy `workspace-continuity`; do zadań w terminalu — `workspace-codex-cli` i `workspace-agent-cli`.

## Pierwsze zadanie

Uruchom `hermes` w nowym katalogu i wklej prompt z [fikcyjnego briefu ogrodu](starter/examples/community-garden/brief.md). Agent ma zapisać `output/garden-handoff.md`, odnotować wynik w `TASKS.md` i nie wymyślać osoby ani terminu dla otwartego dyżuru. Porównaj wynik z [przykładową notatką](starter/examples/community-garden/expected-handoff.md). W tym ćwiczeniu niczego nie wysyłasz.

![Cykl pracy: brief, wykonanie, weryfikacja, przekazanie i przegląd](assets/first-task-flow.png)

## Raporty i Dreaming

[Przewodnik i ćwiczenie](starter/GUIDE.md) pokazują gotowy cykl. Raport dzienny lub tygodniowy czyta wpisy z lokalnego dziennika i pokazuje ostatni odnotowany stan zadania w danym okresie. Dreaming wskazuje wzorce poparte osobnymi zadaniami i dowodami, ale **nie zmienia pamięci ani skilli**. Najpierw możesz to sprawdzić na fikcyjnych danych, bez uruchamiania modelu.

Potrzebujesz czegoś więcej? [Katalog zewnętrznych skilli](starter/SKILL_CATALOG.md) prowadzi do konkretnych wersji na GitHubie i opisuje wymagania. Starter niczego z niego nie instaluje automatycznie.

## Gdzie co trafia

![Pamięć projektu: kontekst, zadania, fakty, decyzje i dowody](assets/workspace-map.png)

- `TASKS.md` — status zadań, dowody i następne kroki.
- `ACTIVE_CONTEXT.md` — krótka notatka, od czego wznowić pracę.
- `memory/` — potwierdzone fakty, decyzje i opcjonalny dziennik pracy, niezależne od pamięci profilu.
- `.hermes/skills/` — [22 procedury](starter/SKILL_MAP.md): design, marketing, rolki, Meta Ads, SEO, budowanie, Step Beyond i praca projektowa.
- `templates/` i `examples/` — gotowe formularze i fikcyjne ćwiczenie.
- `evidence/`, `reports/`, `learning/` — własne katalogi na dowody, raporty i propozycje usprawnień.

Instalator nie zmienia Twojego profilu, kluczy ani automatyzacji. Nie nadpisuje istniejących katalogów. Zapiski i wyniki pracy są domyślnie ignorowane przez Git; to zabezpieczenie przed przypadkowym dodaniem, a nie kontrola dostępu. Jeśli chcesz automatycznie ładować własne reguły, możesz samodzielnie utworzyć `AGENTS.md`.

Z katalogu sklonowanego startera uruchom `python3 workspace.py doctor ../my-agent-workspace`, aby sprawdzić strukturę. Dodaj `--dry-run` do `init`, aby najpierw zobaczyć plan instalacji.

[Licencja MIT](LICENSE) · Projekt społeczności AI Evolution Polska, nie oficjalny produkt Nous Research.

> **Nowy czat nie powinien oznaczać zaczynania od zera.** Wypróbuj na jednym projekcie. Jeśli oszczędzi Ci kolejnego tłumaczenia tego samego — daj ⭐ i podeślij komuś, kto buduje z agentami.
