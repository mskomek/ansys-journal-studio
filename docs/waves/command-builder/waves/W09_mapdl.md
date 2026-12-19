# W09 — MAPDL / APDL komut kütüphanesi

## 1. Amaç ve başlangıç koşulu
Bağımlılıklar: W03,W04. Önce `../EXECUTION_PROTOCOL.md` ve `../RESEARCH_PROTOCOL.md` oku. Gerçek HEAD ve mevcut implementasyonu yeniden incele. Bağımlılık eksikse bu wave'in bağımsız alt işlerini ayır, kalanları BLOCKED olarak raporla. Başlangıçta STATUS ve ilgili önceki wave raporunu kontrol et.

## 2. Görev sahibi ve araştırma
**Luna:** implementasyon, kaynak doğrulama, test, audit, düzeltme, commit. **OpenCode HY4 Flash:** HY4: version-matched Command Reference, processor applicability, syntax/blank defaults; inventory per root. Araştırma gerekiyorsa batch ID, command ID listesi, kaynak ve field-level evidence zorunlu; sonuçları Luna onaylamadan üretime almaz.

## 3. Uygulama işleri
Mevcut mapdl_commands.json ve official index crosswalk; PREP7, element types, material/real constants/sections, geometry, mesh, selection/components, parameters/macros/control flow, SOLU loads/BC/analysis, solve, POST1/POST26, file/database/export, utility commands. Processor applicability, positional comma arguments, omitted-field semantics, label enums, unit system (not universally fixed), defaults dependent on element/load, starred commands and macro constructs. Distinguish true command vs syntax block. Versions actual official supported evidence; split packs; no fabricated APDL defaults. Child per processor/domain.

## 4. Doğrulama ve kabul testleri
APDL exact comma/blank serialization, ET/MP/mesh/SOLVE/post examples, invalid processor warning, star blocks, current-unit dependent values, inventory reconciliation, MAPDL linter regression.

Ek olarak ortak Ruff, diff check, ilgili regresyon, full suite ve audit kapıları uygulanır. Test iddiası gerçek exit code/log ile desteklenir; SKIP/NOT_RUN ayrı.

## 5. Kapanış / son durum
MAPDL independent registry and tested renderer coverage; full documented workflow metadata and gaps.

Luna wave raporuna başlangıç/son SHA, child commit listesi, değişen dosyalar, kaynak ve kapsam sayıları (varsa), test ve audit sonucu, bilinen engeller, kalan işler ve sonraki wave'i yazacak. `../templates/WAVE_REPORT.md` ve `../templates/AUDIT.md` kullan. Yalnız ilgili dosyaları stage et; her tamamlanan child commit, ana kapanış commit, STATUS güncelle. Commit yoksa wave PASS değil. Push/merge yok.
