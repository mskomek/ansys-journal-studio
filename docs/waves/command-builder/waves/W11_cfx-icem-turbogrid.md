# W11 — CFX, CFD-Post, ICEM CFD, TurboGrid

## 1. Amaç ve başlangıç koşulu
Bağımlılıklar: W03,W04. Önce `../EXECUTION_PROTOCOL.md` ve `../RESEARCH_PROTOCOL.md` oku. Gerçek HEAD ve mevcut implementasyonu yeniden incele. Bağımlılık eksikse bu wave'in bağımsız alt işlerini ayır, kalanları BLOCKED olarak raporla. Başlangıçta STATUS ve ilgili önceki wave raporunu kontrol et.

## 2. Görev sahibi ve araştırma
**Luna:** implementasyon, kaynak doğrulama, test, audit, düzeltme, commit. **OpenCode HY4 Flash:** HY4 per dialect: CCL, CFX-Pre, CFD-Post CSE, ICEM replay/Tcl, TurboGrid sessions. Araştırma gerekiyorsa batch ID, command ID listesi, kaynak ve field-level evidence zorunlu; sonuçları Luna onaylamadan üretime almaz.

## 3. Uygulama işleri
Source release/actual scripting languages verify; CFX domain/physics/boundaries/solver, CFD-Post load/locations/variables/plots/export, ICEM geometry/topology/blocking/mesh/quality/export, TurboGrid blade geometry/topology/mesh/quality/export. CCL structured blocks and END not generic positional commands; session/replay Tcl quoting and required objects; distinguish file formats and entrypoint. Existing linter packs and fixtures do not prove complete command inventory. Child per product + serializer adapter only when verified.

## 4. Doğrulama ve kabul testleri
CCL structured blocks, Tcl escaping, CSE/session fixtures, context-dependent required values, workflow category mapping, no invalid command inserted, existing fixture regressions.

Ek olarak ortak Ruff, diff check, ilgili regresyon, full suite ve audit kapıları uygulanır. Test iddiası gerçek exit code/log ile desteklenir; SKIP/NOT_RUN ayrı.

## 5. Kapanış / son durum
All four product inventory/coverage, product-specific render status and verified workflow classification.

Luna wave raporuna başlangıç/son SHA, child commit listesi, değişen dosyalar, kaynak ve kapsam sayıları (varsa), test ve audit sonucu, bilinen engeller, kalan işler ve sonraki wave'i yazacak. `../templates/WAVE_REPORT.md` ve `../templates/AUDIT.md` kullan. Yalnız ilgili dosyaları stage et; her tamamlanan child commit, ana kapanış commit, STATUS güncelle. Commit yoksa wave PASS değil. Push/merge yok.
