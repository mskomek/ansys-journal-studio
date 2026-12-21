# W14 — Second-pass audit

- High: Switching tabs must restore the document release and product context.
  Context restoration is applied for recognized document dialects.
- Medium: Recreating wx applications across test modules caused native errors.
  A session-scoped fixture now retains the application. The full suite passed.
- Medium: The Workflow view has only the unclassified bucket until sourced
  workflow packs are available.

## Continuation second pass — 2026-12-19

**PARTIAL**. Child a9b468d localizes mapped workflow group labels. Native wx tests cover Turkish group text. Existing browser views expose selected mappings and unclassified records.

Full product and mode hierarchy depends on source-backed workflow mappings. Manual accessibility acceptance remains open.

## Tur 9 — W14-C39 native acceptance second pass

**PASS for the requested filter, workflow-label, catalog-size, and preference
checks; W14 remains `PARTIAL`.** The tests compare the complete native filter
results with the Fluent 25.2 source-scoped IDs, including all shared `all`
paths. They verify the MAPDL SAVE/RESUME database placement and build/solve
labels under both locales. Tree and A–Z use the 7,194-record loaded catalog
with 250 visible rows per page; the view choice survives app close and reopen.
The focused native wx selection passed **17 tests**, and Ruff passed.

No new high-severity issue was found in this requested scope. The test does not
close the remaining full product workflow-mapping or manual accessibility
gaps. No ANSYS command was executed.
