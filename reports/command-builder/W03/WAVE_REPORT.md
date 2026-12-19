# W03 — Registry schema

Status **PASS** for the local schema and migration. Starting commit
`d891051`, implementation `11c96632926de6c28b1497363bc3492ff0dee130`.

The v2 contract retains original rows and IDs, validates defaults, source
references and acyclic prompt graphs, and loads checksum-pinned offline packs.
The shipped pack migrates all 4,882 rows without assigning inferred parameters.
The legacy linter remains independent. Literal catalog overlap is recorded in W00.

Five focused schema tests passed after the final validation adjustment. Full
suite passed 112 tests before that adjustment. Ruff and diff checks passed.
HY4 source research remains blocked by the W00 provider limit. No new command
facts or runtime claims were added.
