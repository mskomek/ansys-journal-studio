# Acceptance verification

All commands below were run on Windows from this repository root with Python 3.12.4 and the repository virtual environment.

## Environment and quality

```powershell
uv venv .venv --python 3.12
uv pip install -e ".[dev,gui]"
.venv\Scripts\ruff.exe check .
.venv\Scripts\python.exe -m pytest -q
```

The UI polish rerun reported `All checks passed!` from Ruff and `98 passed in 6.78s` from pytest. The suite includes GUI smoke, severity marker mapping and colours, status counts, locale parity, offline/import architecture, source line limits, CLI JSON/error exits, parity fixtures, and the exported ANSYS engine contract loader.

## CLI

```powershell
.venv\Scripts\ansys-journal-studio.exe tests\fixtures\fluent_valid_25r2.jou --dialect fluent --format json --fail-on none
.venv\Scripts\ansys-journal-studio.exe tests\fixtures\mapdl_unbalanced_block.dat --dialect mapdl --format json --fail-on error
```

The valid Fluent fixture produced JSON with one file and zero diagnostics, exit code `0`. The unbalanced MAPDL fixture produced JSON with two errors and exit code `1`.

## GUI and screenshot

```powershell
.venv\Scripts\python.exe -m ansys_journal_studio
.venv\Scripts\python.exe scripts\capture_screenshots.py
```

The module launch remained alive as a GUI process during the launch check and was then stopped. The GUI smoke test opened `fluent_missing_version.jou`, linted it, displayed diagnostics and severity icons, switched English and Turkish, and closed the frame. The screenshot script captured a selected detail card, welcome page, docked command browser, and Turkish interface in `docs/screenshots/`.

## Plugin export and host contract

```powershell
.venv\Scripts\python.exe -m ansys_journal_studio.plugin_export --out <output-dir>
```

The export contains API v2 `org.hpcclient.ansyslint` version `0.2.0`, including the existing trusted engine entrypoint and hash-pinned files. The contract test loaded the exported package with the host application's `spec_from_file_location` package layout and exercised `lint_text`.

The exported payload was staged in `hpc-client-gui-plugins/plugins\ansys-lint\0.2.0` on a feature branch of the plugins repository. In that checkout, `python -m pytest -q` reported `188 passed in 446.45s`, and `python scripts/validate_registry.py` reported `OK: registry is valid.`

## Offline and architecture checks

`tests/test_acceptance.py` checks import syntax and parses imports to reject `hpc_gui`, wx imports under `core`, and network/SSH modules. It also verifies English/Turkish key parity and that Python files under `src` and `tests` stay at or below 450 lines. The full-suite result above includes those checks.

## Scope notes

No Ansys binary, HPC service, SSH connection, or remote operation was run. The PyInstaller spec is included for a later Windows one-directory build. No commit or push was made.

## Reviewer UI polish

```powershell
.venv\Scripts\ruff.exe check .
.venv\Scripts\python.exe -m pytest -q
.venv\Scripts\python.exe scripts\capture_screenshots.py
```

Ruff reported `All checks passed!`; pytest reported `98 passed in 6.78s`. The screenshot command wrote `main-window.png`, `welcome.png`, `command-browser.png`, and `turkish-ui.png`. Captures show a selected diagnostic card, grouped searchable commands and help, and translated toolbar/filter labels.
