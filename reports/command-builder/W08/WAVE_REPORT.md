# W08 — Fluent release comparison

Status **PARTIAL**. The four archived path lists were compared locally.
`inventory-diff.json` contains file hashes, unique counts and adjacent-release
differences. The source files are identified in the source archive under
`references/fluent-command-catalogs` by release and filename.

| Release | Paths | Added | Removed |
| --- | ---: | ---: | ---: |
| 24.2 | 4828 | — | — |
| 25.1 | 4784 | 59 | 103 |
| 25.2 | 4882 | 121 | 23 |
| 26.1 | 4944 | 70 | 8 |

The lists have no per-entry mode or argument evidence. These differences describe
the archives, and official release completeness remains unverified. W06 and W07
are blocked, so no new release-specific executable records were promoted.
The comparison regression passed and Ruff passed.
