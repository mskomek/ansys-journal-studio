# W13 — İş akışı ontolojisi ve sıralama veri motoru

## 1. Amaç ve başlangıç koşulu
Bağımlılıklar: W03,W06–W12 araştırma çıktıları; partial data ile geliştirilebilir. Önce `../EXECUTION_PROTOCOL.md` ve `../RESEARCH_PROTOCOL.md` oku. Gerçek HEAD ve mevcut implementasyonu yeniden incele. Bağımlılık eksikse bu wave'in bağımsız alt işlerini ayır, kalanları BLOCKED olarak raporla. Başlangıçta STATUS ve ilgili önceki wave raporunu kontrol et.

## 2. Görev sahibi ve araştırma
**Luna:** implementasyon, kaynak doğrulama, test, audit, düzeltme, commit. **OpenCode HY4 Flash:** HY4: resmî workflow task order, prerequisite and alternatives for every product, verify source per edge. Araştırma gerekiyorsa batch ID, command ID listesi, kaynak ve field-level evidence zorunlu; sonuçları Luna onaylamadan üretime almaz.

## 3. Uygulama işleri
Workflow graph per product/release/mode/variant, stage stable ID/rank, command memberships many-to-many, prerequisites AND/OR/conditional, optional/alternative paths, loops/restart explicit (no accidental DAG cycles). Meshing geometry→sizing→surface→regions/layers→volume→quality; fault-tolerant/manual alternatives. Solution setup→init→run→results with restart/case import alternative; MAPDL PREP7/SOLU/POST; all W10–12 products with researched stage maps. Command sort by stage/rank/subcategory, tie-break stable path/ID; utilities and unknown visibly categorized. One registry record can appear in multiple branches without duplicate identity. Order is guidance not auto execution. Child per ontology engine, product mapping groups, validation.

## 4. Doğrulama ve kabul testleri
Deterministic ordering, independent workflows, alternative prereq, unknown bucket, multiple membership, cyclic reference rejection, all eligible records map or explicit unknown.

Ek olarak ortak Ruff, diff check, ilgili regresyon, full suite ve audit kapıları uygulanır. Test iddiası gerçek exit code/log ile desteklenir; SKIP/NOT_RUN ayrı.

## 5. Kapanış / son durum
Workflow packs for all scope products; audited per edge provenance and counts.

Luna wave raporuna başlangıç/son SHA, child commit listesi, değişen dosyalar, kaynak ve kapsam sayıları (varsa), test ve audit sonucu, bilinen engeller, kalan işler ve sonraki wave'i yazacak. `../templates/WAVE_REPORT.md` ve `../templates/AUDIT.md` kullan. Yalnız ilgili dosyaları stage et; her tamamlanan child commit, ana kapanış commit, STATUS güncelle. Commit yoksa wave PASS değil. Push/merge yok.
