# W16 — Browser performance

Status **PARTIAL**. Implementation `299ff87` replaces truncation with
250-entry pages, indexes search text, caches projections, debounces search and
disables stale insertion while filtering. Every record remains searchable.

Native Windows measurements, 20 filter samples per run

| Dataset | Index and first page | Filter p95 |
| --- | ---: | ---: |
| Shipped 4,882 | 40.18 ms | 73.14 ms |
| Synthetic 10,000 | 40.30 ms | 9.93 ms |
| Synthetic 50,000 | 165.17 ms | 29.00 ms |
| Synthetic 50,000, tree view | 258.66 ms | 35.55 ms |

The W00 synchronous filter/tree p95 was 3481.04 ms. The new measurement includes
one page of results. A separate tracemalloc run peaked at 33,639,169 Python
bytes for 50,000 synthetic records, excluding native allocations.
Use `scripts/benchmark_command_browser.py` with a private profile path to repeat.

Full suite 129 passed; Ruff and diff checks passed. Synthetic tests cover
last-record search, pagination and search clearing. Manual DPI and screen-reader
acceptance remain unverified.
