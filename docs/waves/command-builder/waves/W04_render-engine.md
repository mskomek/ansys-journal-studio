# W04 — Parametre, prompt ve journal render motoru

## 1. Amaç ve başlangıç koşulu
Bağımlılıklar: W03. Önce `../EXECUTION_PROTOCOL.md` ve `../RESEARCH_PROTOCOL.md` oku. Gerçek HEAD ve mevcut implementasyonu yeniden incele. Bağımlılık eksikse bu wave'in bağımsız alt işlerini ayır, kalanları BLOCKED olarak raporla. Başlangıçta STATUS ve ilgili önceki wave raporunu kontrol et.

## 2. Görev sahibi ve araştırma
**Luna:** implementasyon, kaynak doğrulama, test, audit, düzeltme, commit. **OpenCode HY4 Flash:** HY4: resmî syntax, Fluent TUI prompt/quoted values, APDL delimiter ve diğer dialect özellikleri; Luna doğrular. Araştırma gerekiyorsa batch ID, command ID listesi, kaynak ve field-level evidence zorunlu; sonuçları Luna onaylamadan üretime almaz.

## 3. Uygulama işleri
Typed value validation: integer/decimal finite, enum/bool/token/string/path/list/vector/expression, units and constraints, explicit required vs default; locale-independent numbers. Command renderer interface per dialect; Fluent TUI positional prompt sequence, branch/repeat, session default token ancak kanıtlanırsa, quote/escape ve newline; Scheme/Python/APDL ve diğer dialect'ler için gerçek serializer (unsupported açık). APDL boş alan/virgül sırası, string escaping; Python/Scheme metin güvenliği; kod çalıştırma yok, eval/exec yok. Menü navigasyonu executable olarak eklenmez; unknown/required unresolved durumda güvenli block veya ayrı açık taslak comment (runnable değil). File paths local/remote target farkı; hiçbir dosya oluşturma/execute yok. Snapshot/golden tests verified examples ile; linter sonucu runtime proof değil. Child: validators; prompt evaluator; Fluent renderer; other renderer scaffolding/verified adapters.

## 4. Doğrulama ve kabul testleri
Golden exact output, nested conditional, repeat, quote injection, Unicode/path with spaces, negative invalid values, unsupported dialect fail closed, no mutation/eval, zero vs missing.

Ek olarak ortak Ruff, diff check, ilgili regresyon, full suite ve audit kapıları uygulanır. Test iddiası gerçek exit code/log ile desteklenir; SKIP/NOT_RUN ayrı.

## 5. Kapanış / son durum
Deterministic render result + warnings/errors + resolved parameter provenance; verified examples generate; unknown safe.

Luna wave raporuna başlangıç/son SHA, child commit listesi, değişen dosyalar, kaynak ve kapsam sayıları (varsa), test ve audit sonucu, bilinen engeller, kalan işler ve sonraki wave'i yazacak. `../templates/WAVE_REPORT.md` ve `../templates/AUDIT.md` kullan. Yalnız ilgili dosyaları stage et; her tamamlanan child commit, ana kapanış commit, STATUS güncelle. Commit yoksa wave PASS değil. Push/merge yok.
