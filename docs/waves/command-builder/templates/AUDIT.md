# Luna audit — Wxx/Cyy

- Reviewer: Luna; ayrı review context / same-agent second pass:
- Reviewed source SHA/diff hash, scope, UTC, tools:
- Referans: kabul kriterleri, gerçek kaynaklar, test logları:

| Finding ID | Severity (Critical/High/Medium/Low) | File:line / record ID | Evidence | Impact | Reproduction | Fix commit | Retest | Status |
|---|---|---|---|---|---|---|---|---|

## Kontrol başlıkları
- Requirement coverage; yanlış kapsam veya eksik kabul kriteri.
- Source provenance per field, version/mode, TUI vs API, current default vs öneri, unknowns.
- Schema and migration parity; menu nodes vs executable; aliases; prompt branching; renderer exact syntax.
- GUI event routing, dirty state, cancel/undo, i18n, accessibility, offline and performance.
- Security, credential exclusion, source license; package resources, CLI/plugin compatibility.
- Test independence, native wx vs skips, runtime vs static, SHA/exit/log consistency.
- Git staged scope, clean state, unrelated changes, no push/merge.

## Karar
PASS / PARTIAL / BLOCKED / FAIL. Açık High/Critical PASS'i engeller. Medium/Low risk ve gerekçesi yazılır. Düzeltmeler sonrası audit tekrarlanır; önceki bulgular silinmez.
