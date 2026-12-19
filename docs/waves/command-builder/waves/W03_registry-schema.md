# W03 — Registry v2 şeması ve migration

## 1. Amaç ve başlangıç koşulu
Bağımlılıklar: W00. Önce `../EXECUTION_PROTOCOL.md` ve `../RESEARCH_PROTOCOL.md` oku. Gerçek HEAD ve mevcut implementasyonu yeniden incele. Bağımlılık eksikse bu wave'in bağımsız alt işlerini ayır, kalanları BLOCKED olarak raporla. Başlangıçta STATUS ve ilgili önceki wave raporunu kontrol et.

## 2. Görev sahibi ve araştırma
**Luna:** implementasyon, kaynak doğrulama, test, audit, düzeltme, commit. **OpenCode HY4 Flash:** HY4: sürümlü command schema örnekleri ve resmî kaynak türleri; şema tasarımı Luna. Araştırma gerekiyorsa batch ID, command ID listesi, kaynak ve field-level evidence zorunlu; sonuçları Luna onaylamadan üretime almaz.

## 3. Uygulama işleri
core/commands wx/network bağımsız alan modeli, schema validator ve deterministic migration yaz. Kimlik product/release/mode/language/path; command kind executable/menu/alias/unknown; workflow memberships; parameters ordered typed, required/optional, default kind literal/runtime/context/suggested/required/unknown/none, false/0/empty ayrımı; conditional/repeat/prompt graph; source refs per field; preconditions, dependencies, constraints, headless, verification levels. V1 registry tüm satırları lossless taşı, boş parameters unknown vs proven no-args ayrımı, mevcut ID koru veya explicit mapping. Legacy linter catalog API ayrıdır; parity crosswalk, source precedence; nested product/release packs manifest ve checksum. JSON schema/data validation deterministic, schema version handling ve unknown extension policy. Build/runtime offline; packaging patterns sonraki gate öncesi de test. Child: model; migration; data loader; validation.

## 4. Doğrulama ve kabul testleri
Schema positive/negative, duplicate ID, invalid default, cyclic prompt graph, zero/false, v1 parity counts, old loader compatibility, missing/corrupt pack, import wx-free.

Ek olarak ortak Ruff, diff check, ilgili regresyon, full suite ve audit kapıları uygulanır. Test iddiası gerçek exit code/log ile desteklenir; SKIP/NOT_RUN ayrı.

## 5. Kapanış / son durum
Versioned registry contract, migration script, validation tests; hiçbir v1 kayıt kaybolmaz.

Luna wave raporuna başlangıç/son SHA, child commit listesi, değişen dosyalar, kaynak ve kapsam sayıları (varsa), test ve audit sonucu, bilinen engeller, kalan işler ve sonraki wave'i yazacak. `../templates/WAVE_REPORT.md` ve `../templates/AUDIT.md` kullan. Yalnız ilgili dosyaları stage et; her tamamlanan child commit, ana kapanış commit, STATUS güncelle. Commit yoksa wave PASS değil. Push/merge yok.
