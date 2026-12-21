# W05 — Insert Command ve Insert with Edit GUI

Status **PASS** for the shipped-command native wx acceptance. Starting HEAD
`9de5fd9a3593f56ab20ed581d14d8f886ad4588b`; Tur 6 child commit is recorded in
the W20 audit.

Native Windows Python 3.12.4 / wxPython 4.4.0 tests send all 46 default-
renderable shipped commands through both Insert Command and Insert with Edit.
They check the live preview, accepted text and one-step Undo. Additional tests
cover an explicit user value for a complete ICEM signature, the documented
Fluent `/solve/initialize` example, and an invalid MAPDL value that disables
insertion. AQWA record insertion/Undo and unresolved-command draft-comment
fallback are also covered by the native suite. No command is executed by ANSYS.

Focused `tests/test_catalog_insertion.py`: **18 passed**. The tested shipped
catalog has 81 complete signatures; 46 are default-renderable. Unknown
signatures remain draft-only. Product/runtime execution remains outside this
wave and is still unverified under W19.
