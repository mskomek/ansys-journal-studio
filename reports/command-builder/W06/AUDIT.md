# W06 — Continuation audit

## Current second pass — 2026-12-21 Tur 3

**PARTIAL**. The older HTTP 429 observations below apply to earlier probes.
The current Go HY4 research and Luna's direct source re-open both succeeded.
Nine selected official Ansys Fluent 25.2 pages were reachable by unauthenticated
HTTP with status 200 and no redirect. The PyFluent `/version/25.2/` URL returned
404; the stable PyFluent page identifies release 0.45.0 and is not treated as
Fluent 25.2 TUI evidence.

Selected Meshing file and mesh chapters contain 446 unique command paths; all
446 match the local Fluent 25.2 catalog. This does not establish the full
Meshing TUI denominator. The thin-volume example dialog documents ordered
fields and defaults, but is not promoted as a complete signature. No catalog
records changed. See the W06 wave report and selected chapter comparison.

- High, open. HY4 web access returned HTTP 429. No research response has been
  obtained and no production record has been promoted.
- Medium, contained. Installed GUI help IDs can resemble TUI paths, but the
  spelling match does not establish TUI semantics or prompt order. The
  comparison records only derived IDs, the source hash and counts.
- Structural and manual-review tools were tested with synthetic fixtures.
  They cannot establish source truth or grant production verification.

The final permitted HY4 Free packet retry also returned HTTP 429 before any
research output at that time. The later Tur 3 Go probe supersedes that access
finding for the selected Fluent pages; full inventory and signature coverage
remain partial.

## Continuation second pass — 2026-12-19

**PARTIAL**. Fluent 25.2 meshing has 95 documented paths and no complete signatures. The selected file, mesh and solve chapter comparison covers 1,305 unique headings. See chapter-comparison-solve.json and the current packet index.

Path and mode evidence does not establish prompt order. No full Fluent denominator is claimed. OpenCode Go replaced the rate-limited Free transport with explicit user authorization.
