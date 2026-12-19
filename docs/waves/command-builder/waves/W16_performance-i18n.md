# W16 — Büyük katalog performansı, erişilebilirlik, i18n ve offline

## 1. Amaç ve başlangıç koşulu
Bağımlılıklar: W05,W14. Önce `../EXECUTION_PROTOCOL.md` ve `../RESEARCH_PROTOCOL.md` oku. Gerçek HEAD ve mevcut implementasyonu yeniden incele. Bağımlılık eksikse bu wave'in bağımsız alt işlerini ayır, kalanları BLOCKED olarak raporla. Başlangıçta STATUS ve ilgili önceki wave raporunu kontrol et.

## 2. Görev sahibi ve araştırma
**Luna:** implementasyon, kaynak doğrulama, test, audit, düzeltme, commit. **OpenCode HY4 Flash:** Yok. Araştırma gerekiyorsa batch ID, command ID listesi, kaynak ve field-level evidence zorunlu; sonuçları Luna onaylamadan üretime almaz.

## 3. Uygulama işleri
Replace 5000 slice and legacy dialog 2000 limit if used; lazy child population or pagination with all records searchable and visible count, cancellation/debounce/stale result guard; thread-safe wx updates on GUI thread, bounded cache, no freeze when closing, Expand All large tree responsive and cancellable if needed. Benchmark W00 same env: load/search/expand memory/latency; propose p95 search ≤250 ms after debounce for current dataset, no UI freeze >500 ms where feasible, report real measurements and budget adjustment with evidence. Keyboard, focus, screen-reader labels, narrow pane, DPI/theme EN/TR; local preferences tests. Runtime no network; graceful corrupt data. Child: loader/index; rendering; perf; accessibility.

## 4. Doğrulama ve kabul testleri
Synthetic 10k/50k (label synthetic) and real dataset, no truncation, search exact last record, cancel close, stale callback, native wx responsive smoke, EN/TR keys, no network/core wx import.

Ek olarak ortak Ruff, diff check, ilgili regresyon, full suite ve audit kapıları uygulanır. Test iddiası gerçek exit code/log ile desteklenir; SKIP/NOT_RUN ayrı.

## 5. Kapanış / son durum
Complete discoverability with measured performance, no silent cap, accessibility and locale evidence.

Luna wave raporuna başlangıç/son SHA, child commit listesi, değişen dosyalar, kaynak ve kapsam sayıları (varsa), test ve audit sonucu, bilinen engeller, kalan işler ve sonraki wave'i yazacak. `../templates/WAVE_REPORT.md` ve `../templates/AUDIT.md` kullan. Yalnız ilgili dosyaları stage et; her tamamlanan child commit, ana kapanış commit, STATUS güncelle. Commit yoksa wave PASS değil. Push/merge yok.
