# W16 — Büyük katalog performansı, erişilebilirlik, i18n ve offline

Status **PARTIAL**. Tur 6 started at
`3b4960d7b3e823268b0fe97dae4a38e8b02c2325`; the child commit is recorded in
the W20 audit. Existing 250-entry pages, indexed search, cached projections,
debounce and stale-selection guard remain in place.

EN/TR locale tests now require identical keys, non-empty string values and
definitions for every literal `i18n.text(...)` key in the GUI source. The scan
found and fixed three missing accessibility/view labels: `access.diagnostics`,
`view.selector` and `view.mode_selector`. Native wx tests check Command Browser
search/tree accessible names, keyboard focus and forward/backward focus
traversal, plus delivery of a tree key event.

Focused locale and native browser keyboard/focus tests: **2 passed**. Manual
high-DPI layout and screen-reader acceptance remain open and were not run, so
W16 remains PARTIAL.

Previously recorded native Windows measurements (20 filter samples per run)
remain the performance evidence; they were not repeated in Tur 6.

| Dataset | Index and first page | Filter p95 |
| --- | ---: | ---: |
| Shipped 4,882 | 40.18 ms | 73.14 ms |
| Synthetic 10,000 | 40.30 ms | 9.93 ms |
| Synthetic 50,000 | 165.17 ms | 29.00 ms |
| Synthetic 50,000, tree view | 258.66 ms | 35.55 ms |

The old synchronous shipped filter/tree p95 was 3481.04 ms. The 50,000-row
tracemalloc peak was 33,639,169 Python bytes and excludes native allocations.
