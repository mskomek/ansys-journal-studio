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
