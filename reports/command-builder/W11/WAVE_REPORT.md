# W11 — Product research gate

Status **BLOCKED** for CFX, CFD-Post, ICEM CFD and TurboGrid. No version-matched command inventory and
field-level prompt evidence were established for this scope. Existing linter
dialect support does not establish a complete browser inventory.

The required OpenCode HY4 Flash research probe returned HTTP 429 in W00.
No alternate model was used. No command, default or workflow order was inferred.

## Continuation evidence — 2026-12-19

**PARTIAL**. Child 763fa68 added source-linked CFX, CFD-Post, ICEM and TurboGrid guide references.

The references describe selected workflows. No command inventory or executable signatures are asserted for these products.

## 2026-12-20 — CFD-Post continuation

**PARTIAL**. `2952377` added documented `>print` syntax and its HARDCOPY
precondition. `6d787d6` added `>chart` with a required object name. Both
adapters accept a conservative filename or identifier subset. `b1bf00a`
recorded `>import`, `>export`, `>calculate` and `>delete` as partial and exposed
their documented fields for browser search. Their signatures cannot be rendered.

The official 25.2 sources and research log are listed in W06. CFD-Post now has
10 documented paths and 6 complete signatures. The official total remains
unknown. Singleton settings, full import and deletion semantics, other products
and runtime behavior remain unverified. `pytest-cfdpartial-ui.log` passed 265
tests. Ruff and diff checks passed. See `AUDIT-20261220-cfdpost.md`.
