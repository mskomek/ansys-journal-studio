# W08 second-pass audit — 2026-12-21

**Decision: PARTIAL.** The source-backed version mappings and selected release
availability checks pass. W08 as a whole remains PARTIAL because the five TUI
chapters per release are not the complete Fluent TUI denominator, and this work
does not establish full native prompt signatures.

## Independent review

Luna checked the official source evidence, API target mapping, provenance IDs,
catalog lifecycle records, focused/full test logs, package hashes, and current
W17 outputs a second time. The independent audit script reported PASS. Its log
is retained under the task round4 folder and included in `SHA256SUMS.txt`.

- 48 direct HTTP records: 41 returned 200 and seven candidate URLs returned
  404. All recorded requests had no redirect or sign-in marker and include a
  SHA-256 body hash. The intended TUI, migration, release-notes, and selected
  PyFluent pages returned 200.
- The four version records match official enum members and values: `v242` /
  `24.2.0`, `v251` / `25.1.0`, `v252` / `25.2.0`, and `v261` / `26.1.0`.
- All eight curated `introduced` / `removed` entries match New / Deleted
  events in the corresponding official migration page and resolve a registered
  release-specific source.
- Official selected chapter counts and adjacent release differences are
  recorded in `official-source-diff.json`; these counts do not claim full TUI
  coverage.
- The new linter behavior warns when a curated command is used before its
  documented release and errors when a curated command is used after removal.
  Replacement guidance comes only from explicit migration text.
- PyFluent package documentation version 0.45.0, the Fluent release represented
  by the current API reference, and FluentVersion target values remain separate
  fields. Generated Python TUI wrappers are not treated as native TUI prompt
  signatures.

The first targeted test run had five test assertion errors caused by test code
using mapping access on `SourceRef` and a wrong report key. The assertions were
corrected; the final targeted run passed. No failing implementation test
remains. The first offline build attempt also found no pip module inside the
project `.venv`; the wheel was then built and installed with the available
system Python 3.12.4 pip using `--no-index`, with package hashes verified.

## Child commits

- W08-C32 — `6a23abe1fff1641972c55c1268cb883ce8fbb45e`, official Fluent and
  PyFluent source evidence and version mapping.
- W08-C33 — `a3bdbcd5fe458fc942af97a06fa0fc2703f0fd1d`, version-specific
  command availability, source links, and tests.

## Remaining boundaries

W17 coverage r25 was not created. Its deterministic candidate output and
`unresolved.jsonl` were byte-identical to coverage r24/current output because
no command-pack record changed. W06 index v29 remains at 226 packets because
no new reviewed command-ID batch was created. Real ANSYS execution is
**NOT_RUN**; W19 remains **BLOCKED**. No cluster, SSH, license, push, PR, merge,
release, or tag operation occurred.
