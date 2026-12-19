# W19 — Gerçek ANSYS lokal doğrulama ve uçtan uca senaryolar

## 1. Amaç ve başlangıç koşulu
Bağımlılıklar: W05,W06–W18 relevant scope. Önce `../EXECUTION_PROTOCOL.md` ve `../RESEARCH_PROTOCOL.md` oku. Gerçek HEAD ve mevcut implementasyonu yeniden incele. Bağımlılık eksikse bu wave'in bağımsız alt işlerini ayır, kalanları BLOCKED olarak raporla. Başlangıçta STATUS ve ilgili önceki wave raporunu kontrol et.

## 2. Görev sahibi ve araştırma
**Luna:** implementasyon, kaynak doğrulama, test, audit, düzeltme, commit. **OpenCode HY4 Flash:** HY4 only for documentation clarification; Luna runtime tests and audit. Araştırma gerekiyorsa batch ID, command ID listesi, kaynak ve field-level evidence zorunlu; sonuçları Luna onaylamadan üretime almaz.

## 3. Uygulama işleri
Only local authorized licensed ANSYS, no HPC/SSH/remote license changes; confirm version/mode and isolated temp directory. Use benign minimal geometry/case fixtures, no private production data; capture recorder prompts, session context and generated journal, compare actual output. Test Fluent meshing workflows geometry→volume mesh, solution mesh→setup→run→results, MAPDL and other products if installed; each product/version matrix separately, timeout and process cleanup, license/resource guard; do not launch unsupported product blindly. Distinguish static lint pass, dry-run, recorded command match and successful runtime. No fabricated defaults; update registry with source evidence and retest only changed records. Missing license/install -> NOT_RUN/BLOCKED, no runtime readiness claim.

## 4. Doğrulama ve kabul testleri
Native GUI build journal then actual ANSYS execution (where authorized), transcript with version and exit/status, artifacts, expected outputs, timeout, no external cluster; repeat critical cases; compare source/default changes.

Ek olarak ortak Ruff, diff check, ilgili regresyon, full suite ve audit kapıları uygulanır. Test iddiası gerçek exit code/log ile desteklenir; SKIP/NOT_RUN ayrı.

## 5. Kapanış / son durum
Runtime evidence matrix and verified commands; untested product/version explicitly NOT_RUN. Offline readiness separate.

Luna wave raporuna başlangıç/son SHA, child commit listesi, değişen dosyalar, kaynak ve kapsam sayıları (varsa), test ve audit sonucu, bilinen engeller, kalan işler ve sonraki wave'i yazacak. `../templates/WAVE_REPORT.md` ve `../templates/AUDIT.md` kullan. Yalnız ilgili dosyaları stage et; her tamamlanan child commit, ana kapanış commit, STATUS güncelle. Commit yoksa wave PASS değil. Push/merge yok.
