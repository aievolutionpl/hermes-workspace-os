# Hermes Workspace OS — szybki start

Gotowy katalog do pracy z [Hermes Agent](https://github.com/NousResearch/hermes-agent): zadania, aktywny kontekst, pamięć projektowa, cztery skille i pierwsze ćwiczenie na fikcyjnych danych. [English README](README.md)

**Potrzebujesz:** [skonfigurowanego Hermesa](https://hermes-agent.nousresearch.com/docs/getting-started/quickstart) z własnym modelem, Gita i Pythona 3.10+. Na Windows użyj WSL. Sam instalator workspace’u nie potrzebuje klucza ani połączenia z modelem.

```bash
git clone https://github.com/aievolutionpl/hermes-workspace-os.git
cd hermes-workspace-os
python3 workspace.py init ../my-hermes-workspace
cd ../my-hermes-workspace
```

1. Otwórz `START_HERE.md`. Przejrzyj skille w `.hermes/skills/`. Jeżeli chcesz je włączyć, uruchom `hermes skills trust` w nowym katalogu. Cofniesz to przez `hermes skills untrust`. Bez włączania skilli możesz poprosić agenta o odczyt lokalnych plików `SKILL.md`.
2. Uruchom `hermes` **w nowym katalogu**. Wklej prompt z `examples/community-garden/brief.md`. Poleć agentowi przygotowanie i sprawdzenie notatki przekazania zadania — bez wysyłania wiadomości i bez prawdziwych danych.
3. Porównaj `output/garden-handoff.md` z przykładem i sprawdź status `DEMO-01` w `TASKS.md`. Potem użyj tej samej struktury do własnej pracy.

`TASKS.md` to tablica zadań, `ACTIVE_CONTEXT.md` to punkt wznowienia pracy, a `memory/FACTS.md` to trwałe fakty o projekcie, nie globalna pamięć Hermesa. Te notatki i foldery robocze są domyślnie ignorowane przez Git. Opcjonalny `AGENTS.md` możesz napisać samodzielnie, jeśli chcesz, żeby Hermes automatycznie czytał Twoje reguły projektowe.

Chcesz zobaczyć listę plików przed instalacją? W sklonowanym repo dodaj `--dry-run` do `init`. `python3 workspace.py doctor ../my-hermes-workspace` sprawdza strukturę gotowego katalogu. Instalator nie nadpisuje istniejących katalogów ani nie zmienia profili, uprawnień, automatyzacji czy kluczy.

[Audyt i plan](docs/audit-and-roadmap.md) · [Granice bezpieczeństwa](SECURITY.md)
