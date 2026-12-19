# W18 — Packaging, CLI and plugin

Status **PASS** for the implemented packaging contract. W06–W17 data
limitations remain open. Start `4c91ee6`; children `1930141` (frozen entry),
`e52ddb7` (host adapter and CLI), `8bb0945` (guides and screenshot).

The Windows PyInstaller entry uses an absolute import. The initial frozen
build produced no usable window; after the entry-point fix, the rebuilt
application opened a native window and exited with code 0 on close.
The host adapter now reads the file-result path from the actual API field.
The optional standalone command-check import is guarded in the exported CLI.

| Check | Result |
| --- | --- |
| Offline wheel build and install into separate venv | PASS, exit 0 |
| Installed pack loading | PASS, 4,882 Fluent and 162 MAPDL |
| Installed CLI fixture with command checks | PASS, exit 0 |
| Plugin export | PASS, exit 0 |
| Native host adapter regression | PASS |
| Windows frozen build and window smoke | PASS, exit 0 |
| Full pytest | 131 passed, exit 0 |
| Ruff and diff check | PASS, exit 0 |

CI already defines native Windows and Linux core jobs. Remote CI was not run.
The screenshot shows an unverified entry; no verified command signature is
implied. No plugin registry or external repository was modified.

## Continuation evidence — 2026-12-19

**PASS for the implemented packaging contract**. The final offline wheel was installed into an isolated environment. It loaded 6,259 records and 18 workflow definitions. The installed TYPE command rendered successfully. Plugin API v2 export and all 37 file hashes passed.

The complete requested catalog remains partial. No external registry or release was changed.
