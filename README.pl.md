![Hermes Workspace OS — gotowy katalog do pracy z Hermes Agent](assets/workspace-banner.png)

# Hermes Workspace OS

**Przygotuj Hermesowi miejsce do pracy, do którego możesz wrócić następnego dnia.** Starter tworzy katalog projektu: tablicę zadań, notatkę do wznowienia, pamięć potwierdzonych faktów i cztery skille. Pierwsze ćwiczenie pokazuje, jak przejść od briefu do zapisanego i sprawdzonego wyniku.

[English README](README.md) · [Audyt i plan](docs/audit-and-roadmap.md) · [Granice bezpieczeństwa](SECURITY.md)

## Szybki start

Potrzebujesz **Gita**, **Pythona 3.10+** i [Hermesa skonfigurowanego z własnym modelem](https://hermes-agent.nousresearch.com/docs/getting-started/quickstart). Na Windows użyj WSL. Sam instalator workspace’u nie wymaga kluczy ani dodatkowych paczek Pythona.

```bash
git clone https://github.com/aievolutionpl/hermes-workspace-os.git
cd hermes-workspace-os
python3 workspace.py init ../my-hermes-workspace
cd ../my-hermes-workspace
```

Otwórz `START_HERE.md`. Jeśli chcesz włączyć skille projektowe, przejrzyj `.hermes/skills/` i wpisz `hermes skills trust` **w nowym katalogu**. Cofniesz zgodę poleceniem `hermes skills untrust`. Bez nadawania zaufania możesz poprosić agenta o odczyt lokalnych plików `SKILL.md`.

## Pierwsze zadanie

Uruchom `hermes` w nowym katalogu i wklej prompt z [fikcyjnego briefu ogrodu](starter/examples/community-garden/brief.md). Agent ma zapisać `output/garden-handoff.md`, odnotować wynik w `TASKS.md` i nie wymyślać osoby ani terminu dla otwartego dyżuru. Porównaj wynik z [przykładową notatką](starter/examples/community-garden/expected-handoff.md). W tym ćwiczeniu niczego nie wysyłasz.

![Pierwsze zadanie: przeczytaj brief, zapisz notatkę, zweryfikuj otwarty dyżur i uzupełnij tablicę](assets/first-task-flow.png)

## Gdzie co trafia

![Mapa projektu: start, zadania i kontekst, pamięć projektu, skille, szablony i przykłady](assets/workspace-map.png)

- `TASKS.md` — status zadań, dowody i następne kroki.
- `ACTIVE_CONTEXT.md` — krótka notatka, od czego wznowić pracę.
- `memory/FACTS.md` — potwierdzone fakty o projekcie, nie globalna pamięć Hermesa.
- `.hermes/skills/` — przyjęcie zadania, weryfikacja, przekazanie pracy i higiena pamięci.
- `templates/` i `examples/` — gotowe formularze i fikcyjne ćwiczenie.

Instalator nie zmienia Twojego profilu, kluczy ani automatyzacji. Nie nadpisuje istniejących katalogów. Zapiski i wyniki pracy są domyślnie ignorowane przez Git; to zabezpieczenie przed przypadkowym dodaniem, a nie kontrola dostępu. Jeśli chcesz automatycznie ładować własne reguły, możesz samodzielnie utworzyć `AGENTS.md`.

Z katalogu sklonowanego startera uruchom `python3 workspace.py doctor ../my-hermes-workspace`, aby sprawdzić strukturę. Dodaj `--dry-run` do `init`, aby najpierw zobaczyć plan instalacji.

[Licencja MIT](LICENSE) · Projekt społeczności AI Evolution Polska, nie oficjalny produkt Nous Research.
