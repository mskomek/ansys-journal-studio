# W17 — Registry kalite kapısı, kaynak lisansı ve kapsam denetimi

## 1. Amaç ve başlangıç koşulu
Bağımlılıklar: W06–W16. Önce `../EXECUTION_PROTOCOL.md` ve `../RESEARCH_PROTOCOL.md` oku. Gerçek HEAD ve mevcut implementasyonu yeniden incele. Bağımlılık eksikse bu wave'in bağımsız alt işlerini ayır, kalanları BLOCKED olarak raporla. Başlangıçta STATUS ve ilgili önceki wave raporunu kontrol et.

## 2. Görev sahibi ve araştırma
**Luna:** implementasyon, kaynak doğrulama, test, audit, düzeltme, commit. **OpenCode HY4 Flash:** HY4 targeted re-research unresolved/high-risk batches only; Luna independent audit. Araştırma gerekiyorsa batch ID, command ID listesi, kaynak ve field-level evidence zorunlu; sonuçları Luna onaylamadan üretime almaz.

## 3. Uygulama işleri
Build deterministic coverage report per product/release/mode/language/stage: source universe vs inventory, executable/menu/alias/unknown, researched/unresearched, signature complete, verified defaults per parameter, context/required/unknown, doc vs runtime verified, render-ready, workflow classified; reconcile denominators and no double count aliases. Audit all generated records via automated schema/invariants and all high-risk/conditional/default changes manual, deterministic representative sample remaining + field verification evidence. Unreachable URLs, conflicting sources, license metadata, source checksums, pack build determinism. Unknown unresolved values don't qualify for ready. Fix findings in child commits; no bulk copied proprietary docs.

## 4. Doğrulama ve kabul testleri
Coverage arithmetic, zero denominator semantics, stable ID counts, per-field source validity, duplicate, no unknown-as-verified, deterministic rebuild hash, sample log.

Ek olarak ortak Ruff, diff check, ilgili regresyon, full suite ve audit kapıları uygulanır. Test iddiası gerçek exit code/log ile desteklenir; SKIP/NOT_RUN ayrı.

## 5. Kapanış / son durum
Machine-readable coverage.json + human report + unresolved ledger; explicit per-product GO/PARTIAL; zero hidden unknown.

Luna wave raporuna başlangıç/son SHA, child commit listesi, değişen dosyalar, kaynak ve kapsam sayıları (varsa), test ve audit sonucu, bilinen engeller, kalan işler ve sonraki wave'i yazacak. `../templates/WAVE_REPORT.md` ve `../templates/AUDIT.md` kullan. Yalnız ilgili dosyaları stage et; her tamamlanan child commit, ana kapanış commit, STATUS güncelle. Commit yoksa wave PASS değil. Push/merge yok.
