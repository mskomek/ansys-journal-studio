# W16 — Tur 6 independent second-pass audit

**Decision: PARTIAL.** Starting HEAD:
`3b4960d7b3e823268b0fe97dae4a38e8b02c2325`.

| Severity | Finding | Evidence and disposition |
| --- | --- | --- |
| High — closed | EN/TR catalogs could have different keys, empty values or omit labels used by the UI. | Acceptance checks compare key sets, reject empty/non-string values, and statically collect literal GUI `i18n.text` keys. It found three missing keys; both locale catalogs now define them. |
| Medium — closed for automated checks | Command Browser focus and keyboard traversal lacked native wx evidence. | Native wx tests verify localized accessible names, search-to-tree forward focus, tree-to-search backward focus and delivery of a down-key event to the focused tree. |
| Medium — open/manual | DPI scaling and screen-reader behavior were not exercised. | No physical DPI variants or screen reader were available in this run. Manual acceptance remains open. |
| Medium — evidence retained | Large-catalog performance figures predate Tur 6. | Report labels existing 2026-12-20 native measurements as prior evidence; no new benchmark is claimed. |

Focused native Windows locale and keyboard/focus tests: **2 passed**. A
same-agent second pass checked the locale-key scan and native focus assertions.
High-DPI and screen-reader acceptance remain `NOT_RUN`; W16 cannot be marked
PASS until those manual gates close.
