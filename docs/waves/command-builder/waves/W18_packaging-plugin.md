# W18 — Paketleme, CLI ve HPC Client GUI plugin sözleşmesi

## 1. Amaç ve başlangıç koşulu
Bağımlılıklar: W03–W17 implemented subset. Önce `../EXECUTION_PROTOCOL.md` ve `../RESEARCH_PROTOCOL.md` oku. Gerçek HEAD ve mevcut implementasyonu yeniden incele. Bağımlılık eksikse bu wave'in bağımsız alt işlerini ayır, kalanları BLOCKED olarak raporla. Başlangıçta STATUS ve ilgili önceki wave raporunu kontrol et.

## 2. Görev sahibi ve araştırma
**Luna:** implementasyon, kaynak doğrulama, test, audit, düzeltme, commit. **OpenCode HY4 Flash:** Yok. Araştırma gerekiyorsa batch ID, command ID listesi, kaynak ve field-level evidence zorunlu; sonuçları Luna onaylamadan üretime almaz.

## 3. Uygulama işleri
Update pyproject package-data for nested packs/manifests and PyInstaller spec resources; verify source checkout, installed wheel clean venv, standalone GUI launch, offline no resource path assumptions. Preserve CLI and trusted plugin ID/API v2 engine entry, lazy loading, host import contract and hashes. Plugin payload inclusion only required data/code with compatibility checks; do not touch other repos. Windows CI native wx, Ubuntu core; update CI if coverage needs but no pretending remote run. README TR/EN user guides, screenshots, changelog; actual supported scope documented. Child: package; plugin/CLI; docs/CI.

## 4. Doğrulama ve kabul testleri
Build wheel, install outside repo, registry pack load, CLI fixture exit codes, plugin export and contract, PyInstaller Windows smoke if available, Ruff/full suite, artifact resource inspection.

Ek olarak ortak Ruff, diff check, ilgili regresyon, full suite ve audit kapıları uygulanır. Test iddiası gerçek exit code/log ile desteklenir; SKIP/NOT_RUN ayrı.

## 5. Kapanış / son durum
Installable offline artifact and compatible plugin; packaging blockers logged honestly.

Luna wave raporuna başlangıç/son SHA, child commit listesi, değişen dosyalar, kaynak ve kapsam sayıları (varsa), test ve audit sonucu, bilinen engeller, kalan işler ve sonraki wave'i yazacak. `../templates/WAVE_REPORT.md` ve `../templates/AUDIT.md` kullan. Yalnız ilgili dosyaları stage et; her tamamlanan child commit, ana kapanış commit, STATUS güncelle. Commit yoksa wave PASS değil. Push/merge yok.
