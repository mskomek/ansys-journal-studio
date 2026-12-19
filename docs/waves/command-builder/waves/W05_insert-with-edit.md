# W05 — Insert Command ve Insert with Edit GUI

## 1. Amaç ve başlangıç koşulu
Bağımlılıklar: W01,W02,W03,W04. Önce `../EXECUTION_PROTOCOL.md` ve `../RESEARCH_PROTOCOL.md` oku. Gerçek HEAD ve mevcut implementasyonu yeniden incele. Bağımlılık eksikse bu wave'in bağımsız alt işlerini ayır, kalanları BLOCKED olarak raporla. Başlangıçta STATUS ve ilgili önceki wave raporunu kontrol et.

## 2. Görev sahibi ve araştırma
**Luna:** implementasyon, kaynak doğrulama, test, audit, düzeltme, commit. **OpenCode HY4 Flash:** Yok; GUI Luna. Araştırma gerekiyorsa batch ID, command ID listesi, kaynak ve field-level evidence zorunlu; sonuçları Luna onaylamadan üretime almaz.

## 3. Uygulama işleri
Command pane callback full record/structured request, string-only insert kaldır; backward compatibility gereken çağrıları adapt et. Default insert sadece tamamlanmış geçerli prompt; required/unknown varsa edit dialog veya explicit unresolved uyarı; double click aynı policy. Mevcut Insert Command yanına Insert with Edit...; dynamic wx modal metadata-driven form, text/int/float/enum/bool/path/list/vector/repeat, conditional visibility, validation inline, source/default badge text, units, reset to confirmed/suggested, live exact preview, cancel no side effect. No editor: new doc teklif/oluşturma açık aksiyon; incompatible active tab mode/version uyarı; correct editor/cursor selection, newline policy, single Undo transaction, selection replacement yalnız tasarlanmış policy; Save/Lint and dirty flag. Source missing = no fake fields; raw draft ayrı. Dialog scroll/resizable/DPI, EN/TR keyboard focus and no nested modal hang. Child: dialog model; widgets; preview; insertion integration; UX.

## 4. Doğrulama ve kabul testleri
Native wx default insert, edit/reset, conditional changes, invalid blocked, unknown blocked, cancel leaves text, no editor, undo one step, multiple tabs, multiline newline, i18n, theme.

Ek olarak ortak Ruff, diff check, ilgili regresyon, full suite ve audit kapıları uygulanır. Test iddiası gerçek exit code/log ile desteklenir; SKIP/NOT_RUN ayrı.

## 5. Kapanış / son durum
İki buton çalışır ve doğru journal üretir; kullanıcının değer düzenleme deneyimi testli.

Luna wave raporuna başlangıç/son SHA, child commit listesi, değişen dosyalar, kaynak ve kapsam sayıları (varsa), test ve audit sonucu, bilinen engeller, kalan işler ve sonraki wave'i yazacak. `../templates/WAVE_REPORT.md` ve `../templates/AUDIT.md` kullan. Yalnız ilgili dosyaları stage et; her tamamlanan child commit, ana kapanış commit, STATUS güncelle. Commit yoksa wave PASS değil. Push/merge yok.
