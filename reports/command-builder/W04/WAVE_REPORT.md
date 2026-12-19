# W04 — Prompt rendering

Status **PARTIAL**. Starting commit `29239aa`, implementation `30e5363`.

The offline renderer resolves typed values and conditional prompt graphs,
records provenance and blocks missing evidence. Conservative TUI, APDL numeric
and token, Python and Scheme positional serializers are available.
Synthetic golden tests cover zero, false, branching, repetition, invalid input
and unsupported syntax. Full suite 116 passed; Ruff and diff checks passed.

The official 2025 R2 Fluent prompt and MAPDL /BATCH pages were checked for
general syntax. No shipped command has a verified complete signature, so
real-command golden or runtime acceptance remains blocked on research.
APDL string fields, expression serialization and additional dialects remain
unsupported pending evidence.
