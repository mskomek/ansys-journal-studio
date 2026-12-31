# ANSYS Journal Studio

Welcome to the **ANSYS Journal Studio** Wiki — the user and contributor guide for the unofficial, MIT-licensed, offline desktop editor, command builder, and linter for ANSYS journals and scripts.

> **Disclaimer:** ANSYS Journal Studio is an independent open-source project and is not affiliated with, endorsed by, or sponsored by Ansys, Inc. or any of its affiliates. ANSYS, Fluent, Mechanical APDL, Workbench, CFX, CFD-Post, ICEM CFD, TurboGrid, AEDT, and AQWA are trademarks or product names owned by Ansys, Inc.

---

## Dual Usage Modes

ANSYS Journal Studio is designed for two complementary workflows:

1. **Standalone Desktop Application (`ansys-journal-studio-gui`) & CLI (`ansys-journal-studio`)**
   - Full cross-product offline workbench built with wxPython (`>=4.3.1`) plus a zero-dependency Python core/CLI.
   - Multi-tab journal editor with syntax/dialect detection, live lint-as-you-type diagnostics, line markers, hover tooltips, template gallery, and project explorer.
   - Dockable **Command Browser** indexing **7,211 commands** across **14 ANSYS products** and **4 release baselines (`24.2`–`26.1`)** with deterministic engineering workflow stages (**0 Unclassified**), smart search, curated summaries, official documentation links, and interactive **Edit & Insert**.
   - Available as a portable Windows standalone `.zip` bundle (no Python install required) or via `pip` / wheel.

2. **HPC Client GUI Trusted Tool Plugin (`org.hpcclient.ansyslint`)**
   - Exportable as a hash-pinned **Plugin API v2** payload via `python -m ansys_journal_studio.plugin_export --out <dir>`.
   - Runs as an application-approved **Trusted Tool** inside [HPC Client GUI](https://github.com/mskomek/hpc-client-gui) (`engine/ansys_lint/__init__.py`) with a lightweight embedded wx host panel for pre-flight journal linting before job submission.

---

## Feature Highlights

| Capability | Details |
| --- | --- |
| **Offline Static Linting** | Reads local journals as data only — never executes solver commands, shell commands, or SSH connections. Catches syntax issues, interactive prompts in batch scripts, Windows absolute paths, version-boundary deprecations (`24.2`–`26.1`), and embedded script errors. |
| **14 ANSYS Products** | Fluent (Meshing & Solution TUI + Scheme), Mechanical APDL (`.mac`), Mechanical, Workbench (`.wbjn`), CFD-Post (`.cse`), CFX, ICEM CFD, TurboGrid, SpaceClaim, DesignModeler, AEDT, AQWA, Motion, and System Coupling. |
| **7,211 Commands, 0 Unclassified** | Every command in the shipped catalog is deterministically assigned to numbered top-to-bottom engineering workflow stages (e.g., `1. Session & File I/O` → `7. Display & Switch to Solution`). |
| **Smart Search** | Description-aware, separator-tolerant (`write_mesh` → `/file/write-mesh`), and camelCase-tolerant (`get_system` → `GetSystem`, `sst turbulence` → `/define/models/viscous/kw-sst?`). |
| **Interactive Edit & Insert** | Typed parameter forms with defaults, live command preview, support for custom enum overrides, and custom TUI/APDL argument rendering. |
| **Bilingual UI & Themes** | English and Turkish (`en` / `tr`) interface, System / Light / Dark themes, 720p-friendly adaptive pane layout, and JSON / Markdown diagnostic report export. |

---

## Quick Navigation

- [[Installation and Quick Start|Installation-and-Quick-Start]] — Standalone Windows bundle, `pip` / wheel install, HPC Client GUI plugin, and first-launch walkthrough.
- [[Fluent Meshing and Solution Guide|Fluent-Meshing-and-Solution-Guide]] — Build complete Fluent Meshing and Solution `.jou` journals from scratch using Workflow stages, Smart Search, and Edit & Insert.
- [[Mechanical APDL and Workbench Guide|Mechanical-APDL-and-Workbench-Guide]] — Author `.mac` (MAPDL), `.wbjn` (Workbench), and `.cse` (CFD-Post) scripts with templates and custom parameters.
- [[Smart Search and Ergonomics|Smart-Search-and-Ergonomics]] — Deep dive into numbered stages, multi-version baseline fallback (`24.2`–`26.1`), smart search normalization, and curated summaries.
- [[HPC Client GUI Integration|HPC-Client-GUI-Integration]] — How `org.hpcclient.ansyslint` works as a Trusted Tool, security boundaries, and `plugin_export`.
