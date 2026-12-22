# W17 — Coverage quality gate

Status **PARTIAL**. The deterministic report validates packs, reconciles scoped
counts and emits an unresolved ID ledger. Current coverage is in
`coverage-20261221-r24.json`; it records 7,128 paths, 81 complete signatures,
46 default-renderable records, 7,027 unresolved records and zero runtime-verified
records. Tur 3 adds a separate selected-chapter Fluent comparison: 446 Meshing
and 873 Solution paths, all present in the local catalog. These are not full
mode denominators, so Fluent's full-product denominator remains null. Source
rights remain unverified.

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

## 2026-12-21 — W17-C28 coverage output refresh

**PASS for W17-C28; W17 remains PARTIAL.** The current pack set was regenerated
with `scripts/report_command_coverage.py`. Coverage r24 updates the stale MAPDL
`reviewed_sha256` from `bc8bf19b...` to the current `e25a2fd2...`. The machine
counts remain 7,128 records across 13 scopes, 1,124 documented records, 81
complete signatures, 46 default-renderable records, 4 inline examples, 10
documented action subsets, 7,027 unresolved records and zero runtime records.

The shared `unresolved.jsonl` was stale at 5,044 lines. It now contains 7,027
entries and agrees with r24. Both outputs reproduce byte-identically from the
same current pack data. W06 research-packet index v29 was regenerated to a
temporary output and remained byte-identical at 226 packets; no W06 index
revision was needed.

ICEM's selected seven-page heading denominator remains 799, with 0 missing and
4 outside paths; MAPDL's dictionary denominator remains 1,370, with 0 missing
and 5 outside paths. The local ICEM registry maps its four outside paths to the
parametric replay workflow. Direct re-open of that official 25.2 example page
was blocked by the site sign-in redirect, so the HY4 result remains candidate
evidence only and no signature or broader denominator claim was promoted.

W17-C28 implementation commit: `7aae7b6e33ddec3535dc668435e85f2e2f89ee57`.

## 2026-12-21 — Tur 3 Fluent selected-source reconciliation

**PARTIAL.** The direct source check resolved the previous access uncertainty
for selected Fluent 25.2 pages. The fresh W06 comparison reports 1,305 unique
headings across five selected pages: 446 in the Meshing pages and 873 in the
Solution pages. All selected paths match the current Fluent catalog; missing
official paths are zero within these selected pages.

Coverage r24 remains the latest generated full-pack report. No r25 file was
created because the new comparison is explicitly a five-page subset, not the
complete Fluent TUI reference. Setting its counts in the full mode-level
`official_denominator` fields would claim a complete denominator and would
misstate the 4,718 unknown-mode catalog paths. `unresolved.jsonl` remains
consistent at 7,027 entries because no catalog records changed. W06 index v29
remains at 226 packets because no new command-ID batch was created.

## 2026-12-21 — Tur 7 Fluent 25.2 full TUI denominator (W17-C33)

**PASS for r25 generation and the evidenced Fluent 25.2 TUI path denominators;
W17 remains PARTIAL.** The inventory reconciles the 37 Meshing and Solution TUI
chapter pages linked from the official `flu_tcl.html` index. The unique mode
heading totals are 1,371 Meshing and 3,750 Solution; each includes the 338
shared paths. The disjoint union is 4,783: 1,033 Meshing-only, 3,412
Solution-only and 338 shared. The local catalog contains all 4,783 paths; there
are zero missing official paths and 165 catalog paths outside this TUI index.
The 165 out-of-index paths remain `mode_scope: unknown` and are excluded from
mode denominators.

Coverage r25 contains 7,194 records across 14 scopes, 5,741 documented records,
81 complete signatures, 46 default-renderable records, 4 inline examples and
10 documented action subsets. The unresolved ledger has 6,466 entries. Fluent
25.2 TUI mode counts and official denominators are identical: `all` 338,
`meshing` 1,033 and `solution` 3,412, each with zero missing and zero outside
paths. Fluent `unknown` has 165 records with no claimed official denominator.
No prompt-free or parameter-complete signature was inferred from the TUI pages;
newly classified path records retain `parameter_status: unknown`.

The deterministic report generator and focused regression passed. Full signature
coverage, product source rights and runtime verification remain open; actual
ANSYS execution is `NOT_RUN` and W19 remains `BLOCKED`. See
`AUDIT-20261221-r25.md` and the W20 r22 report for evidence hashes and complete
validation results.

## 2026-12-21 — Tur 8 MAPDL signature coverage refresh (W17-C35)

**PASS for deterministic r26 output; W17 remains PARTIAL.** The coverage
generator ran against the current pack set after W09-C34 and W13-C20. Coverage
r26 contains 7,194 records in 14 scopes, 5,752 documented records, 97 complete
signatures, 51 default-renderable records, 4 inline examples and 10 documented
action subsets. The refreshed unresolved ledger has 6,450 lines. Two runs
produced identical SHA-256 values for both outputs.

MAPDL 25.2 has 1,375 catalog records, 98 documented records, 43 complete
signatures and 23 default-renderable records. Compared with r25, the project
totals changed by +11 documented records, +16 complete signatures, +5
default-renderable records and -16 unresolved records. The new signature
evidence covers 16 commands from direct MAPDL 25.2 reference pages. W09-C34
also supplies five commands with evidence-backed literal defaults that can be
rendered without user input.

The focused coverage regression passed 4 tests. Output hashes and direct HTTP
evidence are recorded in `AUDIT-20261221-r26.md`. Runtime verification remains
zero; actual ANSYS is `NOT_RUN`, W19 remains `BLOCKED`, and source rights remain
unverified.

## 2026-12-21 — Tur 9 deterministic coverage regression (W17-C40)

**PASS for r27 regeneration and package-summary regression; W17 remains
PARTIAL.** Coverage r27 contains 7,194 records across 14 scopes, 5,752
documented records, 97 complete signatures, 51 default-renderable records,
4 inline examples, and 10 documented action subsets. The unresolved ledger
contains 6,450 IDs. The W04 SAVE/RESUME serializer enables explicit filename
input rendering, but contextual `Fname`/`Ext` defaults and the unknown RESUME
`KNOPLOT` value remain unresolved; default-renderable coverage does not rise.

Two fresh runs produced byte-identical coverage and unresolved files. The
coverage r27 output is byte-identical to r26; `unresolved.jsonl` also retains
its r26 bytes and LF-only line endings. The new fast regression verifies these
summary values, line endings, snapshot equality, and repeat-run determinism.
`tests/test_command_coverage.py`: **5 passed**; Ruff passed. Product source
rights and full command denominators remain open. No ANSYS runtime was run.

## 2026-12-22 — Tur 10 r28 MAPDL coverage refresh

**PASS for deterministic r28 output; W17 remains PARTIAL.** The project coverage
script records 7,194 total records, 5,769 documented records, 132 complete
signatures, 53 default-renderable signatures, 4 inline examples, 10 documented
action subsets, 6,415 unresolved IDs and zero runtime-verified records. The
MAPDL 25.2 pack contains 1,375 records and 11 workflows after the seven Tur 10
source-backed workflows were added.

Two report-script runs produced byte-identical coverage and unresolved output.
The unresolved ledger is 6,415 LF-only lines. Coverage SHA-256 is
`47c48036cbbb61d1a935dcea54400e595736e43f83d52ee98007026cd529eaf4`; unresolved
SHA-256 is `23a55465ecc02c5ae0701bbd4e67cf0a2205dbb1c833342fb437ff90b6e63d6f`.
`tests/test_command_coverage.py` passed 5 tests. Full product denominators,
source rights and runtime coverage remain open; actual ANSYS is `NOT_RUN` and
W19 remains `BLOCKED`. See `AUDIT-20261222-r28.md`.

## 2026-12-22 — Tur 11 r29 cross-wave signature refresh

**PASS for deterministic r29 regeneration; W17 remains PARTIAL.** Coverage r29
contains 7,211 records across 16 scopes, 5,786 documented records, 157 complete
signatures, 63 default-renderable signatures, four inline examples, 10
documented action subsets, 6,407 unresolved IDs and zero runtime-verified
records. The unresolved ledger contains 6,407 LF-only lines. Two runs produced
byte-identical coverage and unresolved outputs. Coverage SHA-256 is
`b84adb7e06656d463f491d1affaf1954ed654ab8818f1ee1619724b73e00d417`; unresolved
SHA-256 is `f9144db13ba2d4887d57af0e5daffdb7cd4fa5c4943ff3752c8d3205624f3ca2`.

The Tur 11 child changes add 25 complete signatures: Fluent 25.2 adds
`switch-to-solution-mode`, `cd`, `!cd`, `?` and `ti-menu-load-string`; ICEM
CFD 25.2 adds `ic_unload_mesh`, `ic_set_max_map_size`,
`ic_convert_struct_to_unstruct`, `ic_file_is_ascii`, `ic_rename_family`,
`ic_write_file`, `ic_run_application_batch`, `ic_stopwatch_get_elapsed`,
`ic_hex_split_edge` and `ic_hex_set_family_projection`; CFD-Post adds/promotes
`>import` and `>delete` and adds the two Turbo Post CCL actions `>turbo init`
and `>turbo more vars`; AEDT adds six complete object/property calls. All
accepted command evidence is tied to direct 25.2 source records. The candidate
review records 35 direct HTTP 200 responses. HTTP success does not establish
redistribution rights. AQWA, TurboGrid and System Coupling command candidates
without complete field evidence were not promoted; AQWA MATE cardinality
remains ambiguous.

The AEDT HFSS port-properties workflow is bilingual and source-backed. The
existing System Coupling Forte/Fluent workflow has fresh direct-source
provenance and a regression for its source hash and English/Turkish labels.
Focused W04/W05/W06/W07/W11/W12/W13/W14/W17 tests passed 182 tests; separate
System Coupling workflow and CFD workflow-reference checks passed six and four
tests. The final full native Windows `.venv` suite passed 414 tests after the
last test-expectation update. Ruff, the 450-line Python boundary and
`git diff --check` passed. The wheel/plugin and full logs are listed in the
Tur 11 SHA manifest under the round11 evidence directory.

No runtime count was inferred from source pages. Full command denominators,
source rights and runtime validation remain open; actual ANSYS is `NOT_RUN` and
W19 remains `BLOCKED`. See `AUDIT-20261222-r26.md` for scope and validation
details.
