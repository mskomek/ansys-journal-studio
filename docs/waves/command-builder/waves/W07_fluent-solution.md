# W07 — Fluent Solution 25.2 tam envanter ve parametre araştırması

## 1. Amaç ve başlangıç koşulu
Bağımlılıklar: W03,W04. Önce `../EXECUTION_PROTOCOL.md` ve `../RESEARCH_PROTOCOL.md` oku. Gerçek HEAD ve mevcut implementasyonu yeniden incele. Bağımlılık eksikse bu wave'in bağımsız alt işlerini ayır, kalanları BLOCKED olarak raporla. Başlangıçta STATUS ve ilgili önceki wave raporunu kontrol et.

## 2. Görev sahibi ve araştırma
**Luna:** implementasyon, kaynak doğrulama, test, audit, düzeltme, commit. **OpenCode HY4 Flash:** HY4: solution TUI reference, setup physics, zones, solve, results; her ID batch. Araştırma gerekiyorsa batch ID, command ID listesi, kaynak ve field-level evidence zorunlu; sonuçları Luna onaylamadan üretime almaz.

## 3. Uygulama işleri
Case/mesh/data read, check/scale, solver settings, energy/turbulence/multiphase/species/radiation/combustion/DPM, materials, cell zones, boundary conditions, interfaces, reference values, methods/controls, reports/monitors, initialization, steady/transient/dual-time, calculation, postprocessing/export, save; ayrıca adjoint/optimization, adaptation, parallel/session/file utilities gibi tüm mevcut ana kökler. Komut branch/prompt sequence ve current session vs factory default; model-dependent prompts, boundary names/units, yes/no, convergence settings. Workflow variants steady/transient/restart; unknown mode ile W06 crosswalk. Luna her batch'i source audit ve golden test ile commit eder; listede Other yığılması yerine anlamlı verified/unknown category.

## 4. Doğrulama ve kabul testleri
Schema/crosswalk, representative full journal lint, iterate required count, report/monitor creation, material and boundary conditional, file quoting, no unknown-as-default, coverage counts.

Ek olarak ortak Ruff, diff check, ilgili regresyon, full suite ve audit kapıları uygulanır. Test iddiası gerçek exit code/log ile desteklenir; SKIP/NOT_RUN ayrı.

## 5. Kapanış / son durum
25.2 solution registry tüm ID disposition; kategori/parametre/default/source completeness metrikleri.

Luna wave raporuna başlangıç/son SHA, child commit listesi, değişen dosyalar, kaynak ve kapsam sayıları (varsa), test ve audit sonucu, bilinen engeller, kalan işler ve sonraki wave'i yazacak. `../templates/WAVE_REPORT.md` ve `../templates/AUDIT.md` kullan. Yalnız ilgili dosyaları stage et; her tamamlanan child commit, ana kapanış commit, STATUS güncelle. Commit yoksa wave PASS değil. Push/merge yok.
