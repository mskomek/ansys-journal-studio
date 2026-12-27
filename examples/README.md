# Ansys Journal Studio Examples

Self-contained, lint-clean example journals for **Ansys 2025 R2 (`25.2`)**.

## Included Examples

| Folder | File | Product / Dialect | Description |
| --- | --- | --- | --- |
| `fluent_25r2_pipe_flow/` | `pipe_flow.jou` | Fluent (`fluent`) | Steady incompressible turbulent pipe flow TUI journal (k-omega SST, hybrid init, 200 iterations, write case/data, batch exit). |
| `mapdl_25r2_cantilever_beam/` | `cantilever_beam.mac` | Mechanical APDL (`mapdl`) | Static structural 1 m steel cantilever beam (`BEAM4`, `R`, `K`/`L`/`LMESH`, fixed root `D`, -1000 N tip load `F`, post-processing, `SAVE`). |
| `workbench_25r2_fluid_study/` | `fluid_study.wbjn` | Workbench (`workbench`) | Workbench Python journal creating a Fluent system, sending an embedded 25.2 TUI run, and saving the project. |
| `cfd_post_25r2_summary/` | `summary_report.cse` | CFD-Post (`cfd-post-session`) | CFD-Post session script loading results, defining a mid-plane with pressure and velocity contours, and exiting cleanly. |

## Opening in the GUI

Launch the studio and open any example file via **File -> Open** (or pass the path from the command line):

```powershell
.venv\Scripts\python.exe -m ansys_journal_studio.gui.app
```

## Linting from the CLI

Lint all examples at once (with target release `25.2` and source-backed command checks):

```powershell
.venv\Scripts\python.exe -m ansys_journal_studio.core.ansys_lint.cli examples --version 25.2 --command-checks
```

Or lint a single file:

```powershell
.venv\Scripts\python.exe -m ansys_journal_studio.core.ansys_lint.cli examples/fluent_25r2_pipe_flow/pipe_flow.jou --version 25.2 --command-checks
.venv\Scripts\python.exe -m ansys_journal_studio.core.ansys_lint.cli examples/mapdl_25r2_cantilever_beam/cantilever_beam.mac --version 25.2 --command-checks
.venv\Scripts\python.exe -m ansys_journal_studio.core.ansys_lint.cli examples/workbench_25r2_fluid_study/fluid_study.wbjn --version 25.2 --command-checks
.venv\Scripts\python.exe -m ansys_journal_studio.core.ansys_lint.cli examples/cfd_post_25r2_summary/summary_report.cse --version 25.2 --command-checks
```
