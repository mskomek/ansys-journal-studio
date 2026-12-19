# W01 — New Document ve güvenli belge yaşam döngüsü

## 1. Amaç ve başlangıç koşulu
Bağımlılıklar: W00 yerel baseline. Önce `../EXECUTION_PROTOCOL.md` ve `../RESEARCH_PROTOCOL.md` oku. Gerçek HEAD ve mevcut implementasyonu yeniden incele. Bağımlılık eksikse bu wave'in bağımsız alt işlerini ayır, kalanları BLOCKED olarak raporla. Başlangıçta STATUS ve ilgili önceki wave raporunu kontrol et.

## 2. Görev sahibi ve araştırma
**Luna:** implementasyon, kaynak doğrulama, test, audit, düzeltme, commit. **OpenCode HY4 Flash:** Yok; Luna mevcut wx kodunu inceler. Araştırma gerekiyorsa batch ID, command ID listesi, kaynak ve field-level evidence zorunlu; sonuçları Luna onaylamadan üretime almaz.

## 3. Uygulama işleri
chrome.py ilk tool olarak New Document (Open File solunda), Ctrl+N, File menüsü ve Welcome ekle. Template gallery ayrı kalır. Seçili product/release/dialect için uygun sanal dosya adı/uzantı, her yeni tab için benzersiz ID ve gerçek path=None veya açık model kullan; sahte path ile disk erişimi/recent list yok. Save As ilk save, doğru uzantı, overwrite confirmation, başarısız write/cancel sırasında path değiştirme; normal save, dirty state ve tab başlığı. Tab/window close Save/Discard/Cancel; birden çok dirty tab ve close veto; programatik lint/diagnostics, auto lint, preferences, language switch ve project lint unsaved editor ile güvenli çalışsın. Yeni doc boş; sürüm başlığı otomatik eklenecekse ayrı açık seçenek. Child: new model/creation; save/close; GUI & i18n.

## 4. Doğrulama ve kabul testleri
New toolbar index, Ctrl+N, welcome, multi-tab ID, save cancel/fail/success, dirty close veto/window exit, template regression, unsaved lint, recent list, EN/TR, native wx.

Ek olarak ortak Ruff, diff check, ilgili regresyon, full suite ve audit kapıları uygulanır. Test iddiası gerçek exit code/log ile desteklenir; SKIP/NOT_RUN ayrı.

## 5. Kapanış / son durum
Boş belge tek tıklama; veri kaybı yok; unsaved lint çalışır; ayrı feature commitler.

Luna wave raporuna başlangıç/son SHA, child commit listesi, değişen dosyalar, kaynak ve kapsam sayıları (varsa), test ve audit sonucu, bilinen engeller, kalan işler ve sonraki wave'i yazacak. `../templates/WAVE_REPORT.md` ve `../templates/AUDIT.md` kullan. Yalnız ilgili dosyaları stage et; her tamamlanan child commit, ana kapanış commit, STATUS güncelle. Commit yoksa wave PASS değil. Push/merge yok.
