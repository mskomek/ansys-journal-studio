# W13 — Workflow engine

Status **PARTIAL**. Implementation `126130c` provides deterministic stage
ordering, explicit prerequisite alternatives, source references, scoped
membership and an unknown bucket. Multiple workflow membership is supported.

Three synthetic regression tests and Ruff passed. Source-backed product
workflow packs remain unavailable because W06–W12 research is blocked or
partial. No real workflow order has been invented.

## Continuation evidence — 2026-12-19

**PARTIAL**. Children 0e6e605 and 599c0d8 map selected Fluent initialization methods and MAPDL processor transitions. The MAPDL result branches include POST1 and POST26 alternatives.

The mapped workflows are selected examples. Guide-only references remain separate. Neither workflow establishes a complete runnable journal.

## 2026-12-20 — ICEM and TurboGrid examples

**PARTIAL**. W13-C16 mapped the ICEM parametric replay example in source order.
W13-C17 mapped the TurboGrid batch mesh/save example and clarified that both
orders are documented examples. ICEM blocking and mesh commands lacking full
signatures remain non-renderable. TurboGrid save retains its partial warning.

The 25.2 [ICEM example](https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/icm_user/iuser_replay_usingvar.html)
and [TurboGrid example](https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/tg_ref/tg_ex_mesh_diff_curve_files.html)
establish these specific sequences. The final 276-test suite passed.
## 2026-12-20 — System Coupling example

**PARTIAL**. W13-C19 maps the documented Forte and Fluent steady-state
example. The ordering applies to this example only. See
`AUDIT-20261220-system-coupling.md` for the source and limitations.

## 2026-12-21 Tur 8 — MAPDL core-stage mapping

**PASS for W13-C20; W13 remains PARTIAL.** Fourteen of the new MAPDL commands
are linked to the official Basic Analysis Guide `build` and `solve` stages;
`SAVE` and `RESUME` are grouped in a separate database-operations workflow.
Every new membership stores its own command-reference source ID and direct
HTTP/body-hash metadata. The build, load/solution, and result guide pages also
returned HTTP 200 directly on this pass.

The workflow engine validates command-to-source maps against both stage
membership and the workflow source set. Existing stage edges were not changed;
the new membership is stage guidance and does not declare a dependency order
between commands inside a stage. EN/TR labels were added for the database
workflow. Focused W13 regression and native wx workflow display tests passed
11 tests. Product workflow coverage remains selected and **PARTIAL**.
