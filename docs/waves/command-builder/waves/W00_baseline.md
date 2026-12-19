# W00 — Baseline, kapsam ve araç hazırlığı

## 1. Amaç ve başlangıç koşulu
Bağımlılıklar: Yok. Önce `../EXECUTION_PROTOCOL.md` ve `../RESEARCH_PROTOCOL.md` oku. Gerçek HEAD ve mevcut implementasyonu yeniden incele. Bağımlılık eksikse bu wave'in bağımsız alt işlerini ayır, kalanları BLOCKED olarak raporla. Başlangıçta STATUS ve ilgili önceki wave raporunu kontrol et.

## 2. Görev sahibi ve araştırma
**Luna:** implementasyon, kaynak doğrulama, test, audit, düzeltme, commit. **OpenCode HY4 Flash:** HY4 yalnız public kaynak envanteri ve OpenCode web probe; kod incelemesi Luna. Araştırma gerekiyorsa batch ID, command ID listesi, kaynak ve field-level evidence zorunlu; sonuçları Luna onaylamadan üretime almaz.

## 3. Uygulama işleri
Yerel checkout kimliğini ve iş ağacını belirle; feature branch oluştur. Paket dosyalarını docs/waves/command-builder/ altına yerleştir. README, pyproject, CI, acceptance, plugin export, kaynak manifesti, frame/editor, command pane, dialog, linter kataloglarını oku; dosya:satır bulguları yaz. Registry'yi script ile ölç: toplam ID, unique path/release/mode, category, parametre boş/dolu, source, menu/trailing slash, duplicate, unknown, 5000 üstü ve core katalog farkı. Ürün/dialect/version kapsam matrisi çıkar; toolbar seçimleri ile gerçek veri kapsamını karşılaştır. GUI native ve core baseline ölç, başlangıç screenshot ve katalog yükleme/arama sürelerini al. Yerel OpenCode sürüm/model/web probe ve güvenli sandbox yetkilerini doğrula. Gerçek ANSYS yerel erişim durumunu yalnız izinli kurulum bilgisiyle belirle; başlatma/lisans değişikliği yapma. Child: plan+baseline; inventory; tool probe.

## 4. Doğrulama ve kabul testleri
Ruff, full pytest; Windows native wx varsa ayrı test count; baseline CLI/plugin export; inventory count reconciliation, OpenCode model & web probe log.

Ek olarak ortak Ruff, diff check, ilgili regresyon, full suite ve audit kapıları uygulanır. Test iddiası gerçek exit code/log ile desteklenir; SKIP/NOT_RUN ayrı.

## 5. Kapanış / son durum
Baseline kimliği, scope-matrix, coverage-denominator, tools evidence, baseline test raporu; ilk plan commit. Araştırma engeli varsa W01–W05 yerel işleri devam edebilir.

Luna wave raporuna başlangıç/son SHA, child commit listesi, değişen dosyalar, kaynak ve kapsam sayıları (varsa), test ve audit sonucu, bilinen engeller, kalan işler ve sonraki wave'i yazacak. `../templates/WAVE_REPORT.md` ve `../templates/AUDIT.md` kullan. Yalnız ilgili dosyaları stage et; her tamamlanan child commit, ana kapanış commit, STATUS güncelle. Commit yoksa wave PASS değil. Push/merge yok.
