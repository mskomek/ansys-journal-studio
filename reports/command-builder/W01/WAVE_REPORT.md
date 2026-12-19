# W01 — New Document

Status **PASS** for local offline document lifecycle. Starting commit
`4a67e2ed6b7f05c7c898ced8247b222c0b5ba0f4`; implementation
`4af2d4d1b77cdc54ebc43c85c4a6f37c5b0ad074`.

New Document is first on the toolbar, available in File and Welcome, and bound
to Ctrl+N. Unsaved documents use distinct display names and have no disk path.
Save, Save As, close decisions, dirty titles, template creation and current-document
lint use the document lifecycle module.

Windows native wx focused tests: 7 passed. Full suite before the final minor
cleanup: 104 passed. Focused tests rerun after cleanup, 7 passed. Ruff and
`git diff --check` passed. No ANSYS runtime or internet research was needed.

Second-pass audit checked cancellation, failed writes, duplicate paths, recent
files, close veto, unsaved lint and timer callbacks. The initial smoke run
blocked on the new close prompt because its synthetic edited tab was dirty.
The test now explicitly marks its synthetic content saved before closing.
