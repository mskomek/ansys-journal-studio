# HPC Client GUI Integration

ANSYS Journal Studio is the upstream source of the official **ANSYS Journal Studio (`org.hpcclient.ansyslint`)** plugin for [HPC Client GUI](https://github.com/mskomek/hpc-client-gui).

---

## How `org.hpcclient.ansyslint` Works as a Trusted Tool

In HPC Client GUI's security architecture, normal plugins (cluster providers, lint rule packs, templates) are strictly **declarative data** — they cannot execute Python code.

Executable Python engines are allowed **only** for application-approved **Trusted Tools** explicitly allowlisted in the host application (`hpc-client-gui/src/hpc_gui/plugins/trusted_tools.py`):

| Property | Value |
| --- | --- |
| **Plugin ID** | `org.hpcclient.ansyslint` |
| **Plugin API** | `2` (`schema_version: 1`) |
| **Capability** | `linter-tool` |
| **Entrypoint** | `engine/ansys_lint/__init__.py` |
| **Host Requirement** | `requires_app: ">=1.5.0"` |
| **Host UI Adapter** | `engine/ansys_lint/wx_page.py` (`build_page`) |

Declaring `linter-tool` or `plugin_api: 2` in an arbitrary plugin manifest never grants code execution — only the allowlisted Trusted Tool ID and entrypoint are loaded, and every file in the payload is verified against its SHA-256 hash in `manifest.json` before loading.

---

## Security Boundaries

Both the standalone application and the exported plugin payload obey strict offline security guarantees:

- **Static analysis only**: Reads local journal files as plain text; never executes solver binaries, shell commands, or Python code embedded in journals.
- **Zero network / SSH access**: The linter engine makes no network, SSH, or HPC API calls.
- **Hash-pinned payload**: `manifest.json` records the exact relative path, byte size, role (`linter-engine`, `linter-data`, `documentation`), and SHA-256 digest of every shipped file.
- **Lazy host panel**: `wx_page.py` imports `wx` lazily inside `build_page(parent, initial_paths)` so headless CLI and automated tests work cleanly without wxPython installed.

---

## Standalone App vs. HPC Client GUI Plugin

| Feature | Standalone Desktop App (`ansys-journal-studio-gui`) | HPC Client GUI Plugin (`org.hpcclient.ansyslint`) |
| --- | --- | --- |
| **Offline multi-dialect linter engine** | Full engine (`core/ansys_lint`) | Full engine (`engine/ansys_lint`) |
| **Version-boundary rules (`24.2`–`26.1`)** | Yes | Yes |
| **Lightweight file picker & lint output panel** | — | Yes (`wx_page.py`) |
| **Multi-tab editor, Command Browser (7,211 cmds), Edit & Insert, Template Gallery** | Yes | Available via Standalone App |

---

## Exporting a New Plugin Payload (`plugin_export`)

Maintainers never hand-edit exported plugin files inside the `hpc-client-gui-plugins` registry repository. Instead, changes are made in `ansys-journal-studio` and exported cleanly:

```powershell
# Export into an empty target directory
.venv\Scripts\python.exe -m ansys_journal_studio.plugin_export --out .\.tmp\ansys-lint-0.3.0
```

`plugin_export` automatically:

1. Copies `src/ansys_journal_studio/core/ansys_lint/` (excluding `__pycache__` and `*.pyc`) into `engine/ansys_lint/`.
2. Generates the lazy wx host panel adapter (`engine/ansys_lint/wx_page.py`).
3. Writes `README.md` and `CHANGELOG.md`.
4. Computes SHA-256 hashes and file sizes for every file and writes `manifest.json` (`plugin_api: 2`, `id: org.hpcclient.ansyslint`).

### Publishing to `hpc-client-gui-plugins`

1. Copy the exported directory to a **new immutable version directory** in `hpc-client-gui-plugins/plugins/ansys-lint/<version>/` (never overwrite an already-published version).
2. Add the new version entry to `registry.json` and run the registry validation suite:
   ```powershell
   python scripts/refresh_hashes.py
   python scripts/validate_registry.py
   python -m pytest tests -q
   ```
3. Verify the contract job against `hpc-client-gui` before merging to `main`.
