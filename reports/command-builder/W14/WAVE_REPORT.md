# W14 — Browser views

Status **PARTIAL**. Implementation `ad8b94c` adds Workflow, Command Tree and
A–Z views, product/release/mode filtering, searchable metadata and view
preference persistence. The browser loads the offline Fluent and MAPDL packs.
Unclassified records remain visible in the Workflow view.

Full Windows suite 125 passed; Ruff and diff checks passed. Native tests cover
view switching, context filtering and tree actions. Source-backed workflow
memberships remain blocked, and the 5,000-entry cap remains until W16.

## Continuation evidence — 2026-12-19

**PARTIAL**. Child a9b468d localizes mapped workflow group labels. Native wx tests cover Turkish group text. Existing browser views expose selected mappings and unclassified records.

Full product and mode hierarchy depends on source-backed workflow mappings. Manual accessibility acceptance remains open.
