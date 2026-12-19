# W05 — Command insertion UI

Status **PARTIAL**. Implementation `ac9f218`, starting commit `f174e75`.

Insert Command and Insert with Edit use the same evidence-gated renderer.
The editor provides typed controls, conditional visibility, live preview,
validation and a separately labeled draft-comment option. Insertion is one undo
action. Missing documents require an explicit creation decision, and dialect or
release mismatches block insertion.

Native wx preview, invalid input, undo and tree tests passed. Full suite 118
passed; Ruff and diff checks passed. The shipped registry has no verified
complete signatures, so its entries currently offer draft comments only.
Real-command insertion acceptance remains blocked on source research.
