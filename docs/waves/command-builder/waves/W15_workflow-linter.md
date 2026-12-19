# W15 — Journal bağımlılık ve parametre linter entegrasyonu

## 1. Amaç ve başlangıç koşulu
Bağımlılıklar: W04,W13. Önce `../EXECUTION_PROTOCOL.md` ve `../RESEARCH_PROTOCOL.md` oku. Gerçek HEAD ve mevcut implementasyonu yeniden incele. Bağımlılık eksikse bu wave'in bağımsız alt işlerini ayır, kalanları BLOCKED olarak raporla. Başlangıçta STATUS ve ilgili önceki wave raporunu kontrol et.

## 2. Görev sahibi ve araştırma
**Luna:** implementasyon, kaynak doğrulama, test, audit, düzeltme, commit. **OpenCode HY4 Flash:** HY4 only if new official prerequisite evidence needed; Luna rules/audit. Araştırma gerekiyorsa batch ID, command ID listesi, kaynak ve field-level evidence zorunlu; sonuçları Luna onaylamadan üretime almaz.

## 3. Uygulama işleri
Integrate opt-in/core static validation without breaking linter API or existing diagnostic codes; parse selected dialect conservatively, detect missing required args, out-of-range, wrong product/release/mode, known missing prerequisites only when explicit evidence. External case/restart/session state unknown → advisory not error; conditional branch/control flow, preloaded mesh, includes, nested Workbench source mapping. No auto reorder or insert prerequisite without user choice. Separate source-backed vs heuristic confidence and suppressions. CLI/GUI diagnostic links and line/column accurate. Child: rule model; Fluent; other supported dialect; integration.

## 4. Doğrulama ve kabul testleri
Positive/negative fixtures, externally prepared cases false-positive prevention, comments/quotes, dynamic expressions, embedded offsets, diagnostic severity/source, old API and output compatibility.

Ek olarak ortak Ruff, diff check, ilgili regresyon, full suite ve audit kapıları uygulanır. Test iddiası gerçek exit code/log ile desteklenir; SKIP/NOT_RUN ayrı.

## 5. Kapanış / son durum
Source-backed conservative workflow and parameter checks; no regression of existing lint behavior.

Luna wave raporuna başlangıç/son SHA, child commit listesi, değişen dosyalar, kaynak ve kapsam sayıları (varsa), test ve audit sonucu, bilinen engeller, kalan işler ve sonraki wave'i yazacak. `../templates/WAVE_REPORT.md` ve `../templates/AUDIT.md` kullan. Yalnız ilgili dosyaları stage et; her tamamlanan child commit, ana kapanış commit, STATUS güncelle. Commit yoksa wave PASS değil. Push/merge yok.
