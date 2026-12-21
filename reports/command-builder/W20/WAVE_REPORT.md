# W20 — Luna final audit and delivery

Status **PARTIAL**. Tur 8 started from `6ece6ad1573bb04aa679f36beacf8a803fcda116`
on `codex/ansys-command-builder-waves` with a clean worktree. MAPDL 25.2 gained
16 source-backed complete signatures; W13 maps the new commands into sourced
workflow stages, and W15 exercises source-backed MAPDL choices in the literal
linter. W17 r26 is deterministic and reports 7,194 records across 14 scopes,
97 complete signatures, 51 default-renderable commands and 6,450 unresolved
records.

## Acceptance matrix

| Wave | Result | Evidence |
| --- | --- | --- |
| W04 shipped offline render | PASS | 97 source-backed complete signatures; 51 default-renderable golden outputs; unresolved records fail closed. |
| W05 shipped native insertion | PASS | All 51 default-renderable commands tested through both insertion modes with preview and one-step Undo. |
| W09 MAPDL 25.2 signatures | PARTIAL | 16 new complete signatures; MAPDL has 43 complete signatures. Full signature coverage and runtime remain open. |
| W13 MAPDL workflow mapping | PARTIAL | 16 new commands have source-linked stage membership; the wider workflow ontology remains incomplete. |
| W15 MAPDL literal linter | PARTIAL | Valid and invalid evidenced choices are checked; symbolic values remain skipped. Broader linter coverage is open. |
| W17 coverage and unresolved ledger | PARTIAL | r26 generation and reconciliation PASS; product signature denominators and source rights remain incomplete. |
| W18 packaging contract | PASS | Offline wheel, isolated install and API 2 plugin export verified for the implemented subset. |
| W19 real ANSYS execution | BLOCKED | No licensed runtime was verified; actual ANSYS execution is `NOT_RUN`. |

The final native Windows `.venv` suite passed 335 tests. Ruff passed. The 181
checked first-party Python files are at or below 450 lines (maximum 448); 12
test fixture files were explicitly excluded. The system Python 3.12.4 offline
wheel SHA-256 is `04a473d318b7d515d5246c390239d52608e9adb7dfd6c61780ad96995dbb0ec9`.
All 128 package files match between source, wheel and isolated install. The
installed package loads 7,194 commands and 33 workflows. API 2 plugin
`org.hpcclient.ansyslint` exports 38 files with matching hashes.

Round 8 logs and packaging/source evidence are under
`D:\Projeler\.tmp\ansys-journal-studio\command-builder\20261221\round8\`;
`SHA256SUMS.txt` records their SHA-256 digests. See
`AUDIT-20261221-r23.md` for source, validation and remaining-scope details.
