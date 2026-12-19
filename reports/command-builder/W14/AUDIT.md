# W14 — Second-pass audit

- High: Switching tabs must restore the document release and product context.
  Context restoration is applied for recognized document dialects.
- Medium: Recreating wx applications across test modules caused native errors.
  A session-scoped fixture now retains the application. The full suite passed.
- Medium: The Workflow view has only the unclassified bucket until sourced
  workflow packs are available.
