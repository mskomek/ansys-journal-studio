# W20 — Luna second-pass audit

| Finding | Severity | Result |
| --- | --- | --- |
| Workflow definitions were dropped before browser projection | High | Fixed in `57a1172`; pack loading and native browser tests pass |
| No source-backed complete command signatures | High | Open, W17 ledger contains 5,044 unresolved IDs |
| Official coverage and redistribution rights unverified | High | Open, no official denominator asserted |
| No runtime recorder or solver evidence | High | Open, W19 NOT_RUN |
| No verified real workflow ordering | High | Open, synthetic graph tests only |
| Native accessibility and DPI manual acceptance | Medium | Open, W16 |

Reviewed the branch diff, source gates, renderer, GUI insertion paths,
plugin and package contracts, and evidence counts. Full tests passed on the
source revision named in the wave report. The workflow loader rejects
unmatched releases, unknown references and cycles. The final readiness
decisions remain NO-GO for the complete requested scope.

## Continuation second pass — 2026-12-19

**PARTIAL**. The final implementation at 599c0d8 passed 198 native Windows tests, Ruff and diff checks. The detailed second-pass audit is in CONTINUATION_AUDIT.md.

Full signatures, additional product inventories, source rights and licensed runtime evidence remain open. Complete-scope readiness remains NO-GO.
