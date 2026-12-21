# W09 — MAPDL catalog

Status **PARTIAL**. The existing linter catalog contains 162 entries, including
101 with processor hints and five with processor entry/exit kinds. The offline
MAPDL pack preserves each entry and assigns a stable ID. Its source is the
checksum-pinned existing catalog.

All 162 signatures remain unknown. The catalog is curated and does not establish
the official command denominator or parameter defaults. HY4 research is blocked
by the W00 provider limit. No MAPDL runtime claim is made.

Six schema tests passed, including the MAPDL pack; Ruff passed.

## Continuation evidence — 2026-12-19

**PARTIAL**. The pinned 25.2 dictionary supplies 1,370 linked labels. All are present in the 1,375-path catalog. Ten signatures are complete and thirteen are partial. See dictionary-comparison-installed.json. Children 356a679 through e295b14 review selected syntax and defaults.

Five legacy-only paths remain outside the scoped dictionary. Aliases and processor applicability remain unresolved. Source pages support the promoted fields. The Go packet is a candidate, not authority.
## 2026-12-20 — Mesh and load evidence

**PARTIAL**. W09-C20 promotes MSHAPE and adds source-backed partial
defaults for BF, BFE and LESIZE plus ESIZE field types. The full signatures
of those four commands remain open. See `AUDIT-20261220-mesh-load.md`.
## 2026-12-20 — Dictionary syntax inventory

W09-C22 indexed the versioned dictionary's linked syntax lines. The
1,346 parsed lines and 24 unsupported forms remain distinct. Field names
are read-only until their types, defaults and context are reviewed.
See `AUDIT-20261220-notation.md`.

## 2026-12-21 Tur 5 — Çoklu sürüm sözlüğü ve PyMAPDL API

**PARTIAL.** Resmî MAPDL Command Reference TOC’ları 24.2, 25.1, 25.2 ve 26.1 için doğrudan HTTP 200 ile açıldı. `official-source-diff.json` sürüm metadata’sını, yakalanan gövde hash’lerini, ayrıştırılmış sözlük etiketlerini, ardışık sürüm farklarını ve kısa açıklama değişikliklerini içerir.

Etiket paydaları sırasıyla 1.366, 1.368, 1.370 ve 1.371’dir. Ardışık farklar 24.2→25.1’de +3/−1, 25.1→25.2’de +3/−1 ve 25.2→26.1’da +3/−2’dir. Kısa TOC açıklamalarında 3, 0 ve 2 değişiklik görüldü. Bunlar komut imzası, argüman veya varsayılan değişikliği olarak yorumlanmadı. 25.2 yerel katalog 1.375 yol içeriyor; TOC karşılaştırması yalnızca sözlük etiket paydasını kapsıyor.

Sürüm başına altı muhtemel MAPDL release-notes yolu doğrudan 404 verdi; bu deneme dışındaki olası yayınları dışlamaz. PyMAPDL resmi docs sürüm seçicisi stable 0.74’ü, PyPI JSON `ansys-mapdl-core` 0.74.1’i gösterdi. Paket sürümü ile MAPDL hedef sürümü ayrı tutuldu. İncelenen resmî sayfalarda 24.2/25.1/25.2/26.1’e eşleyen tam uyumluluk tablosu bulunmadı; eşleme `UNKNOWN` kaldı.

Hedefli regresyon: `tests/test_mapdl_version_evidence.py` iki testi kapsar. Genel W09 imza/envanter kapsamı **PARTIAL** ve gerçek MAPDL çalıştırması **NOT_RUN**.

## 2026-12-21 Tur 8 — MAPDL 25.2 çekirdek imzaları

**PASS for W09-C34; W09 remains PARTIAL.** The official 25.2 command pages for
16 previously incomplete signatures were fetched directly over HTTP. All 16
returned 200 at the requested URL, with no redirect or login marker. Their
response body sizes and SHA-256 values are stored with the source entries in
the reviewed overlay. The complete HTTP evidence ledger is retained at
`D:\Projeler\.tmp\ansys-journal-studio\command-builder\20261221\round8\mapdl-25.2-http-evidence.json`.

New complete signatures: `/CLEAR`, `/TITLE`, `/UNITS`, `AUTOTS`, `KBC`,
`TIME`, `DELTIM`, `NSUBST`, `EPLOT`, `NPLOT`, `SAVE`, `RESUME`, `AMESH`,
`VMESH`, `LMESH`, and `NUMCMP`. MAPDL 25.2 complete signatures increased from
27 to 43. Only defaults stated in the reference are literal; TIME-step and
physics-dependent defaults remain contextual, and unspecified defaults remain
unknown. The KBC, AUTOTS, unit, selection and save-mode choices carry
field-level source locators.

The APDL renderer produces reviewed output for documented literal defaults
such as `/CLEAR`, `/UNITS`, `AUTOTS`, `KBC`, and `EPLOT`. `/TITLE` accepts safe
single-line text up to the documented 72-character limit. `SAVE` and `RESUME`
are complete signatures but remain non-renderable because the current APDL
serializer does not support their documented string/path fields. No runtime
behavior is claimed.

Focused W04/W09 validation passed 26 tests across the shipped golden renderer,
the new signature coverage, and MAPDL review regressions. The first focused run
found one missing evidence locator for the unused `--` field on SAVE/RESUME;
the field was tied to the documented blank-slot syntax and the corrected run
passed. W09 remains **PARTIAL** because the 1,370-command official inventory is
not a full-signature denominator and actual MAPDL execution is **NOT_RUN**.

## 2026-12-21 Tur 8 — W09-C35 catalog regression update

**PASS for W09-C35; W09 remains PARTIAL.** The pack schema regression now
asserts the exact 43 complete MAPDL paths and the remaining partial set after
the 16 official-page promotions. The focused multi-wave W04/W05/W09/W13/W15/
W17 selection passed 76 tests. The 1,370-label dictionary remains a path
denominator only; full command signatures and MAPDL runtime are not established.
