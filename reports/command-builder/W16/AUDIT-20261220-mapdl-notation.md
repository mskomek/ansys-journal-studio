# Catalog browser measurement

**PARTIAL**. The native Windows wx benchmark used all 7,128 shipped records
and 32 workflows with an isolated configuration. Catalog loading took
308.81 ms. Index and first-page time and filter p95 were

| View | Index ms | Filter p95 ms |
| --- | ---: | ---: |
| A–Z | 119.89 | 71.49 |
| Tree | 155.20 | 111.06 |
| Workflow | 104.33 | 66.81 |

The measurement used 20 synchronous filter samples per view. It excludes
manual screen-reader and DPI acceptance. Log SHA-256
`1a5de5dc02393668b99c94192b2ffc4d9a9eb963d4eee78bc0931e91e07f4b3b`.
