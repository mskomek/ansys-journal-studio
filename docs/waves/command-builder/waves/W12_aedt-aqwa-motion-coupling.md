# W12 — AEDT, AQWA, Motion, System Coupling ve kapsam kapanışı

## 1. Amaç ve başlangıç koşulu
Bağımlılıklar: W03,W04. Önce `../EXECUTION_PROTOCOL.md` ve `../RESEARCH_PROTOCOL.md` oku. Gerçek HEAD ve mevcut implementasyonu yeniden incele. Bağımlılık eksikse bu wave'in bağımsız alt işlerini ayır, kalanları BLOCKED olarak raporla. Başlangıçta STATUS ve ilgili önceki wave raporunu kontrol et.

## 2. Görev sahibi ve araştırma
**Luna:** implementasyon, kaynak doğrulama, test, audit, düzeltme, commit. **OpenCode HY4 Flash:** HY4 per remaining product, release and actual journal formats; official public indexes. Araştırma gerekiyorsa batch ID, command ID listesi, kaynak ve field-level evidence zorunlu; sonuçları Luna onaylamadan üretime almaz.

## 3. Uygulama işleri
AEDT project/design/geometry/material/excitation/analysis/results (HFSS/Maxwell etc only if scoped, documented); AQWA geometry/hydrodynamic analysis/results; Motion bodies/joints/forces/simulation/results; System Coupling participants/interfaces/data transfer/coupling/solve. Review actual dialect names/file formats in repo; toolbar not equal product coverage. Include any other product/dialect discovered W00, with explicit inventory scope and status; public API count not assumed. For format unsupported by generator preserve read/lint only and disable insertion, document gap. Child per product; create renderer only verified syntax. Reconcile all remaining categories and records.

## 4. Doğrulama ve kabul testleri
Product-specific syntax fixtures, missing context, cross-product exclusion, existing dialect linter regressions, full product matrix inventory.

Ek olarak ortak Ruff, diff check, ilgili regresyon, full suite ve audit kapıları uygulanır. Test iddiası gerçek exit code/log ile desteklenir; SKIP/NOT_RUN ayrı.

## 5. Kapanış / son durum
No known product silently omitted; documented covered and unsupported APIs, versions and workflows.

Luna wave raporuna başlangıç/son SHA, child commit listesi, değişen dosyalar, kaynak ve kapsam sayıları (varsa), test ve audit sonucu, bilinen engeller, kalan işler ve sonraki wave'i yazacak. `../templates/WAVE_REPORT.md` ve `../templates/AUDIT.md` kullan. Yalnız ilgili dosyaları stage et; her tamamlanan child commit, ana kapanış commit, STATUS güncelle. Commit yoksa wave PASS değil. Push/merge yok.
