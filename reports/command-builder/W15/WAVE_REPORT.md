# W15 — Journal dependency and parameter linter integration

**Overall status: PARTIAL. W15-C02: PASS after second-pass correction.** The wave
still has open Fluent, other-dialect, workflow and coverage work.

## C02 closure

- Starting source: `0ef081c668a6565d401050f219aa51d2dccb5d64`.
- Luna's second pass found missing field-level evidence gating for MAPDL enum
  choices and an uncovered invalid literal form (`4D`). The checker and tests now
  require documented choices, recognize source-backed string choices, account for
  documented MAPDL numeric rounding and E/D exponents, and skip uncertain ties.
- The reviewed MSHAPE overlay now records source locators for KEY `0/1` and
  Dimension `2D/3D`. Pack checksum validation passes. No command signature,
  default, prompt order or `lint_text` behavior changed.
- Four focused MAPDL tests passed. The full native Windows suite passed 295 tests;
  Ruff and `git diff --check` passed. Evidence and hashes are recorded in the W20
  audit for 2026-12-21.

## Scope and remaining work

W06 index v29 and W17 coverage r23 were not regenerated: this correction adds
field-level provenance for an already counted MSHAPE signature, so coverage
denominators and record counts do not change. Current coverage remains 7,128
records, 81 complete signatures, 46 default-renderable records and 7,027
unresolved records. Official denominators, source rights, full product coverage
and runtime behavior remain incomplete.

The static checker does not evaluate symbolic parameters, control flow, included
files, command abbreviations or uncertain half-step rounding. Other W15 dialect
checks remain open. No real ANSYS execution occurred; W19 is BLOCKED and runtime
execution is NOT_RUN.

See [AUDIT.md](AUDIT.md) for findings, source references and regression scope.

## 2026-12-21 Tur 8 — MAPDL source-backed choices

**PASS for W15-C03; W15 remains PARTIAL.** New complete MAPDL signatures add
source-backed enum choices for `/CLEAR`, `/UNITS`, `AUTOTS`, `KBC`, `NPLOT`,
`DELTIM`, `NSUBST`, `SAVE`, `RESUME`, and `NUMCMP`. Regression tests show
documented literals pass, numeric literals outside documented choices produce
source-linked advisory warnings, and symbolic identifiers are skipped. The
existing linter eligibility rule still requires complete signatures and
field-level choice evidence. Focused MAPDL/linter tests passed 70 tests. Unknown
alphabetic words remain ambiguous with symbolic parameters and are skipped.
