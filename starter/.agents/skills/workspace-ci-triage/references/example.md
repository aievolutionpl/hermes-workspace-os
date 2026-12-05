# A test depends on the caller's directory

A fictional Python project's Ubuntu job runs `python -m unittest discover -s tests` from the repository root. The first failing step reports `FileNotFoundError: fixtures/menu.json`; the build summary later reports only exit code 1. The fixture lives under `tests/fixtures/`. The developer's IDE starts tests inside `tests/`.

Diagnosis: the test opens a path relative to the process working directory. Running the job's command from the root gives the same error. Resolve the fixture relative to the test module, e.g. `Path(__file__).parent / "fixtures" / "menu.json"`.

Acceptance: the original CI command reads the fixture from a clean checkout. For a local-only result, report the exact command and leave hosted verification pending until the same revision's job completes.
