# W17 — Coverage quality gate

Status **PARTIAL**. The deterministic report validates packs, reconciles scoped
counts and emits an unresolved ID ledger. `coverage.json` pins source hashes.
The two packs contain 5,044 unresolved records and zero verified signatures.
Official denominators and license review remain unknown.

Run `python scripts/report_command_coverage.py --out <file> --unresolved <file>`.
Two independent runs produced identical SHA-256 hashes for both outputs.
The focused coverage test passed. Source-backed manual sampling and full
official reconciliation remain blocked by the research gate.

## 2026-12-20 — CFD-Post continuation

**PARTIAL**. `coverage-20261220-r17.json` records 6,304 paths, 65 complete
signatures, 40 default-renderable records, 4 documented inline examples and
6,219 unresolved records. CFD-Post 25.2 has 10 documented paths, 6 complete
signatures and 5 default-renderable records. Four additional paths retain
source-described fields with incomplete signatures. No runtime evidence or
official CFD-Post denominator is available. The 29 workflows include 17
guide-only references.

## 2026-12-20 — ICEM reference scope

**PARTIAL**. `coverage-20261220-r18.json` records 7,103 paths, 71 complete
signatures, 40 default-renderable records, 4 documented inline examples and
7,012 unresolved records. ICEM has 799 selected reference headings and 6
complete signatures. The selected heading denominator is 799, with zero missing
and zero outside paths. This comparison excludes unrecognized heading formats
and other guide pages. It does not establish full-product coverage. No ICEM
record renders without user input. Runtime records remain zero.

## 2026-12-20 — TurboGrid and example workflows

**PARTIAL**. `coverage-20261220-r19.json` records 7,120 paths, 80 complete
signatures, 45 default-renderable records, 4 documented inline examples,
1 documented action subset and 7,020 unresolved records. The 31 workflows
include 17 guide-only references. Example order is scoped to the cited examples.

ICEM has 803 records. The selected seven-page heading scope has 799 paths,
zero missing and four outside paths taken from the parametric replay example.
TurboGrid has 13 action records, 9 complete signatures and one partial action
subset. Its full object and command denominator is unknown. No runtime
records are verified.

## Continuation evidence — 2026-12-19

**PARTIAL**. coverage-final.json records 6,259 paths, 11 complete signatures, 10 default-renderable records and 6,234 unresolved records. The MAPDL dictionary scope is explicitly defined. The v7 research index contains 197 packets.

No full official denominator is known for Fluent or other products. Source rights remain unverified. Documented menus are excluded from the unresolved signature ledger.
