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
