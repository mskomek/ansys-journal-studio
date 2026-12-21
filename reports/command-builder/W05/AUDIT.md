# W05 — Tur 6 independent second-pass audit

**Decision: PASS** for shipped-command GUI insertion. Starting HEAD:
`9de5fd9a3593f56ab20ed581d14d8f886ad4588b`.

| Severity | Finding | Evidence and disposition |
| --- | --- | --- |
| High — closed | Acceptance could cover only synthetic rows or unresolved legacy entries. | Native wx tests cover every one of the 51 default-renderable shipped commands in both insertion modes. A source-backed ICEM signature with a supplied value and the shipped Fluent solve/initialize example are also exercised. |
| High — closed | Invalid user values could be inserted or produce text changes. | A shipped MAPDL integer field receives invalid text; the dialog displays the validation error, disables Insert and leaves the journal unchanged after cancel. |
| High — closed | A rendered insert might be undoable only in multiple steps. | Each accepted shipped insertion is undone once and the editor returns to its empty state. |
| High — closed | Unknown shipped commands might be inserted as executable text. | Existing native tests verify draft-comment fallback for unresolved Fluent and MAPDL records through both button paths; executable insertion remains disabled. |
| Medium — retained | Manual DPI and screen-reader acceptance is not established by automated GUI tests. | Recorded under W16; these manual checks remain open. |
| Medium — retained | GUI insertion does not establish ANSYS runtime behavior. | No ANSYS process was run. W19 remains `BLOCKED`; runtime is `NOT_RUN`. |

Native Windows Python 3.12.4 / wxPython 4.4.0 focused suite:
`tests/test_catalog_insertion.py` **18 passed**. Same-agent second pass reviewed
the test paths, command data and report claims. Child closure commit is listed
by the W20 audit.

## 2026-12-21 Tur 8 — W05-C35 same-agent second pass

**PASS for W05-C35.** The refreshed native test passes the full 51-command
default-renderable catalog through both Insert Command and Insert with Edit.
The test also checks preview content, accepted text and one-step Undo. The
cross-wave targeted suite passed 76 tests. This pass verifies insertion only;
actual ANSYS remains `NOT_RUN` and W19 is `BLOCKED`.

## 2026-12-21 Tur 9 — W05-C38 second pass

**PASS for the new native insertion cases.** The SAVE and RESUME records are
loaded from the checksum-validated MAPDL 25.2 pack; the test supplies only
explicit values for `Fname`, `Ext`, and RESUME `KNOPLOT`, retaining documented
defaults for the other fields. Both insertion paths assert the exact preview,
accepted text, and one-step Undo. The focused native wx suite passed **22
tests**. This does not establish MAPDL runtime behavior; W19 remains `BLOCKED`
and ANSYS execution is `NOT_RUN`.
