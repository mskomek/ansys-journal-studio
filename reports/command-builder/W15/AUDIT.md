# W15-C02 — MAPDL literal-check second-pass audit

- Reviewer: Luna, same-agent second pass.
- Reviewed source SHA: `0ef081c668a6565d401050f219aa51d2dccb5d64` and the correction diff.
- Scope: MAPDL record eligibility, literal validation, diagnostics, wx independence,
  API compatibility and the 450-line Python limit.
- Official sources opened 2026-12-21: [MAPDL 25.2 MSHAPE reference](https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/ans_cmd/Hlp_C_MSHAPE.html)
  and [MAPDL 25.2 Command Reference, §1.3.3](https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/pdf/Ansys_Mechanical_APDL_Command_Reference.pdf#page=18).

| Finding | Severity | Evidence and impact | Resolution | Retest |
|---|---|---|---|---|
| W15-C02-F1 | Medium | `_literal_problem` read enum choices without requiring field-level evidence. Loaded MSHAPE choices were present, but `parameters.KEY.choices` and `parameters.Dimension.choices` were absent from field evidence. | Added both source-backed choice evidence entries to the reviewed overlay, updated its pack checksum, and require choice evidence before checking an enum. | A fixture with missing Dimension choice evidence produces no diagnostic; verified MAPDL pack loads. |
| W15-C02-F2 | Medium | The original token grammar skipped `4D`, so it missed an invalid documented Dimension literal. Numeric enum comparison also needed MAPDL's documented real-to-integer rounding semantics. | Check evidenced string choices case-insensitively; cover E/D exponent forms and round numeric integer fields. Exact half steps are skipped because the tie direction is not documented here. | `4D` is reported; `2d`, `1.4`, and `1D0` are accepted; `1.6` is reported; `1.5` is skipped. |

The direct 25.2 MSHAPE page documents KEY choices `0` and `1`, Dimension choices
`2D` and `3D`, and the two-field signature. Command Reference §1.3.3 documents
case-insensitive alphabetic input, E/D exponents, and real values rounded when
entered in integer fields. No defaults or prompt ordering were changed.

The checks remain conservative: only exact canonical command paths with complete,
documented prompt/type evidence are eligible. Symbolic parameter values, quoted or
parenthesized expressions, command chaining, include/control-flow files and uncertain
half-step rounding are not evaluated. Diagnostics stay advisory warnings with the
record's source URL and line/column. Command abbreviations are not resolved.

The pre-check `lint_text` output remains unchanged. Opt-in `apply_shipped_checks` and
`lint_with_registry` MAPDL integration are covered. The command/linter modules have no
wx import. Current physical LOC: `mapdl_lint.py` 129, `lint.py` 161, and this test file
56; across 185 first-party Python files the maximum is 448 and none exceeds 450.

Focused tests: 4 passed. Native Windows full suite: 295 passed with Python 3.12.4 and
wxPython 4.4.0. Ruff and `git diff --check` passed. Exact log paths and hashes are in
`reports/command-builder/W20/AUDIT-20261221-r16.md` and
`D:\Projeler\.tmp\ansys-journal-studio\command-builder\20261221\`.

**C02 decision: PASS after correction. W15 overall: PARTIAL.** Remaining dialect,
scope and runtime work is open; actual ANSYS execution remains NOT_RUN.

## 2026-12-21 Tur 8 — W15-C03 second pass

**PASS for W15-C03; W15 remains PARTIAL.** New complete MAPDL records expose
choices only where the 25.2 command page documents them, and each choices field
has matching field evidence. Tests cover valid documented values, invalid
numeric values, source URLs in diagnostics, and symbolic identifiers that must
be skipped. A misspelled alphabetic word cannot be distinguished from a MAPDL
symbolic parameter by this static pass and remains unreported. The focused
MAPDL/linter suite passed 70 tests; no linter API or diagnostic code changed.
