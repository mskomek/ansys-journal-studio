# W05 — Insert Command ve Insert with Edit GUI

Status **PASS** for the shipped-command native wx acceptance. Starting HEAD
`9de5fd9a3593f56ab20ed581d14d8f886ad4588b`; Tur 6 child commit is recorded in
the W20 audit.

Native Windows Python 3.12.4 / wxPython 4.4.0 tests send all 51 default-
renderable shipped commands through both Insert Command and Insert with Edit.
They check the live preview, accepted text and one-step Undo. Additional tests
cover an explicit user value for a complete ICEM signature, the documented
Fluent `/solve/initialize` example, and an invalid MAPDL value that disables
insertion. AQWA record insertion/Undo and unresolved-command draft-comment
fallback are also covered by the native suite. No command is executed by ANSYS.

Focused `tests/test_catalog_insertion.py`: **18 passed**. The tested shipped
catalog has 97 complete signatures; 51 are default-renderable. Unknown
signatures remain draft-only. Product/runtime execution remains outside this
wave and is still unverified under W19.

## 2026-12-21 Tur 8 — W05-C35 refreshed shipped-command boundary

**PASS for the updated insertion scope.** Native wx acceptance asserts all 51
default-renderable shipped commands pass through both insertion modes. The
cross-wave W04/W05/W09/W13/W15/W17 targeted selection passed 76 tests,
including live preview, accepted insertion text and one-step Undo for this W05
path. Unknown commands remain draft-only, and ANSYS execution remains
`NOT_RUN`.

## 2026-12-21 Tur 9 — MAPDL SAVE / RESUME insertion (W05-C38)

**PASS for explicit SAVE/RESUME input acceptance.** Native wx tests drive both
Insert Command and Insert with Edit for each command. They enter a Windows path
containing spaces, verify the live preview and inserted text, and confirm one
Undo restores the empty editor. RESUME also supplies the documented KNOPLOT
value because its default remains unknown. The focused
`tests/test_catalog_insertion.py` suite passed **22 tests**. This remains an
offline editor check; no ANSYS command was run (`NOT_RUN`).
