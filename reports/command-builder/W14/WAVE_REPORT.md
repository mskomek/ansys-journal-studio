# W14 — Browser views

Status **PARTIAL**. Implementation `ad8b94c` adds Workflow, Command Tree and
A–Z views, product/release/mode filtering, searchable metadata and view
preference persistence. The browser loads the offline Fluent and MAPDL packs.
Unclassified records remain visible in the Workflow view.

Full Windows suite 125 passed; Ruff and diff checks passed. Native tests cover
view switching, context filtering and tree actions. Source-backed workflow
memberships remain partial. The browser paginates visible rows at 250 per page.

## Continuation evidence — 2026-12-19

**PARTIAL**. Child a9b468d localizes mapped workflow group labels. Native wx tests cover Turkish group text. Existing browser views expose selected mappings and unclassified records.

Full product and mode hierarchy depends on source-backed workflow mappings. Manual accessibility acceptance remains open.

## 2026-12-21 Tur 9 — native catalog and mode acceptance (W14-C39)

**PASS for the requested native acceptance; W14 remains PARTIAL overall.** The
Fluent 25.2 Meshing selector showed exactly the 1,033 Meshing-only plus 338
shared paths and excluded all Solution-only paths. The Solution selector
showed 3,412 Solution-only plus the same 338 shared paths and excluded all
Meshing-only paths. Native Workflow view checks found the MAPDL database
workflow with SAVE and RESUME and the basic-analysis build/solve stages with
English and Turkish labels. Native Command Tree and A–Z views loaded all
7,194 command records, paged through the first two 250-row pages, and retained
the selected view after closing and reopening the app.

The W14 native browser selection passed **17 tests**; Ruff passed. W14 remains
`PARTIAL` because full product workflow mapping and manual accessibility
acceptance are still open.
