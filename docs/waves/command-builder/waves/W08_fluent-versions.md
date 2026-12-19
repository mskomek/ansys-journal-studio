# W08 — Fluent sürüm farkları 24.2, 25.1, 25.2, 26.1

## 1. Amaç ve başlangıç koşulu
Bağımlılıklar: W06,W07. Önce `../EXECUTION_PROTOCOL.md` ve `../RESEARCH_PROTOCOL.md` oku. Gerçek HEAD ve mevcut implementasyonu yeniden incele. Bağımlılık eksikse bu wave'in bağımsız alt işlerini ayır, kalanları BLOCKED olarak raporla. Başlangıçta STATUS ve ilgili önceki wave raporunu kontrol et.

## 2. Görev sahibi ve araştırma
**Luna:** implementasyon, kaynak doğrulama, test, audit, düzeltme, commit. **OpenCode HY4 Flash:** HY4: her hedef release resmî TUI, migration, release notes; scope exact IDs, additions/removals/changed prompts. Araştırma gerekiyorsa batch ID, command ID listesi, kaynak ve field-level evidence zorunlu; sonuçları Luna onaylamadan üretime almaz.

## 3. Uygulama işleri
Toolbar'da görünen dört sürümü ayrı araştır. 25.2 baz pack'i kör kopyalama; per-version availability, deprecation, renamed/alias, changed default/prompt, removed, mode differences; source migration references. Core fluent_versions/tui catalogs ile fark raporu. Supported vs listed-but-unverified distinction. Aynı değer kanıtlanmışsa shared metadata inheritance explicit source; release override. Yeni keşfedilen komutlar ayrı reviewed batch. Cross-release fallback user sees unavailable/no verified signature; no silent selection. Child per release + migration group.

## 4. Doğrulama ve kabul testleri
Old/new same command with distinct prompt, unsupported version warning, removed command not insertable, migration golden, inheritance parity, package selectors.

Ek olarak ortak Ruff, diff check, ilgili regresyon, full suite ve audit kapıları uygulanır. Test iddiası gerçek exit code/log ile desteklenir; SKIP/NOT_RUN ayrı.

## 5. Kapanış / son durum
Dört sürüm için kapsam tablosu; gerçek kaynakla kanıtlanmayan sürüm support iddiası yok.

Luna wave raporuna başlangıç/son SHA, child commit listesi, değişen dosyalar, kaynak ve kapsam sayıları (varsa), test ve audit sonucu, bilinen engeller, kalan işler ve sonraki wave'i yazacak. `../templates/WAVE_REPORT.md` ve `../templates/AUDIT.md` kullan. Yalnız ilgili dosyaları stage et; her tamamlanan child commit, ana kapanış commit, STATUS güncelle. Commit yoksa wave PASS değil. Push/merge yok.
