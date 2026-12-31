# ANSYS Journal Studio

An unofficial, offline desktop editor, command builder, and linter for ANSYS journals and scripts.  
The Python core and CLI run dependency-free without wxPython; the standalone desktop workbench uses wxPython 4.3.1 or newer.

> **Documentation:** Browse the full [GitHub Wiki](https://github.com/mskomek/ansys-journal-studio/wiki) for product guides, smart search tips, and HPC Client GUI integration.

## Showcase

### Fluent Meshing
![Fluent Meshing workflow](docs/media/01_ansys_fluent_meshing_v2_short.gif)

### Fluent Solution
![Fluent Solution workflow](docs/media/02_ansys_fluent_solution_v2_short.gif)

### Mechanical APDL
![Mechanical APDL workflow](docs/media/03_ansys_mechanical_mapdl_v2_short.gif)

### Workbench
![Workbench workflow](docs/media/04_ansys_workbench_v2_short.gif)

## Highlights (v0.4.0)

- **7,211 Commands Across 14 ANSYS Products — 0 Unclassified:** Every command in the catalog is organized into numbered, top-to-bottom workflow stages across Fluent (Solver & Meshing), Mechanical APDL, Workbench, CFD-Post, CFX, Mechanical, PyAnsys, and more, with **0 Unclassified** entries.
- **Release Baseline Support (`24.2`–`26.1`):** Version-aware linting and command availability rules spanning ANSYS `24.2`, `25.1`, `25.2`, and `26.1`.
- **Smart Description-Aware Search:** Natural separator- and camelCase-tolerant matching across command paths, names, and descriptions (for example, `write_mesh` or `sst turbulence` jump directly to the relevant commands).
- **Interactive `CommandEditDialog`:** Edit parameters with stock editable `ComboBox` choices plus custom arguments, accompanied by curated command summaries and direct links to official ANSYS documentation.
- **4 Annotated Example Journals:** Self-contained, lint-clean `25.2` starter projects under [`examples/`](examples/README.md):
  - [`examples/fluent_25r2_pipe_flow/pipe_flow.jou`](examples/fluent_25r2_pipe_flow/pipe_flow.jou) — Fluent turbulent pipe flow TUI journal
  - [`examples/mapdl_25r2_cantilever_beam/cantilever_beam.mac`](examples/mapdl_25r2_cantilever_beam/cantilever_beam.mac) — Mechanical APDL static structural cantilever beam
  - [`examples/workbench_25r2_fluid_study/fluid_study.wbjn`](examples/workbench_25r2_fluid_study/fluid_study.wbjn) — Workbench Python journal driving Fluent
  - [`examples/cfd_post_25r2_summary/summary_report.cse`](examples/cfd_post_25r2_summary/summary_report.cse) — CFD-Post session script for contours and reporting
- **Dual Distribution:** Available as a **Standalone Windows `.zip`/`.exe` GitHub Release**, as a **`pip` package** (CLI + optional wxPython GUI), and as the **HPC Client GUI Trusted Tool Plugin (`org.hpcclient.ansyslint`)**.

## Distribution & Install

### 1. Standalone Windows Release (`.zip` / `.exe`)

Download the latest Windows bundle from [GitHub Releases](https://github.com/mskomek/ansys-journal-studio/releases), extract the `.zip`, and run `ansys-journal-studio-gui.exe` — no Python installation required.

### 2. Python Package (`pip` / `uv`)

```powershell
# CLI + core linter (pure Python >= 3.12)
pip install .

# Full desktop studio (includes wxPython >= 4.3.1)
uv venv .venv --python 3.12
uv pip install -e ".[dev,gui]"
```

### 3. HPC Client GUI Trusted Tool Plugin (`org.hpcclient.ansyslint`)

Export the hash-pinned Plugin API v2 payload for [HPC Client GUI](https://github.com/mskomek/hpc-client-gui-plugins):

```powershell
python -m ansys_journal_studio.plugin_export --out .\payload
```

The payload retains the application-approved `org.hpcclient.ansyslint` trusted-tool identifier and `engine/ansys_lint/__init__.py` entry point. Its engine loads lazily, preserves the offline linter API used by HPC Client GUI, and includes a lightweight wx host panel.

## Usage

```powershell
# Launch the standalone desktop workbench
ansys-journal-studio-gui

# Launch with a custom profile
ansys-journal-studio-gui --profile path\to\studio.ini

# Lint a journal from the CLI (JSON output, optional source-backed command checks)
ansys-journal-studio path\to\journal.jou --version 25.2 --command-checks --format json
```

When no document is open, the welcome page provides file, project, template, and recent-item actions. Open a journal, confirm its detected dialect and target release (`24.2`–`26.1`), then run **Lint Current** or **Lint Project**. Select any diagnostic to view its explanation, suggested fix, and documentation link.

The docked command browser provides **Workflow** (numbered top-to-bottom stages), **Command Tree**, and **A–Z** views. Verified commands can be inserted directly or customized via `CommandEditDialog`; unverified entries can be inserted as explicitly labeled draft comments. See the [Command Registry Contract](docs/COMMAND_REGISTRY.md) and [Coverage Report](reports/command-builder/W17/coverage-20261222-r29.json) for provenance details.

The **View** menu toggles panes and restores the default layout. Preferences persist language (English / Turkish), system/light/dark theme, editor font size (`Ctrl+=` / `Ctrl+-`), lint-as-you-type, and debounce. Reports can be copied or exported as JSON or Markdown.

## Documentation

- [GitHub Wiki](https://github.com/mskomek/ansys-journal-studio/wiki) — Installation, Quick Start, Fluent Meshing & Solution Guide, Mechanical APDL & Workbench Guide, Smart Search & Ergonomics, and HPC Client GUI Integration
- [Example Journals](examples/README.md)
- [Command Registry Contract](docs/COMMAND_REGISTRY.md)

## License and Affiliation

This project is MIT licensed. It is independent and unaffiliated with Ansys Inc. or any of its affiliates. ANSYS is a registered trademark of Ansys Inc.
