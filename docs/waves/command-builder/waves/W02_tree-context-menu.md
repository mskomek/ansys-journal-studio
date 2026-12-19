# W02 — Command Browser context menu ve tree state

## 1. Amaç ve başlangıç koşulu
Bağımlılıklar: W00. Önce `../EXECUTION_PROTOCOL.md` ve `../RESEARCH_PROTOCOL.md` oku. Gerçek HEAD ve mevcut implementasyonu yeniden incele. Bağımlılık eksikse bu wave'in bağımsız alt işlerini ayır, kalanları BLOCKED olarak raporla. Başlangıçta STATUS ve ilgili önceki wave raporunu kontrol et.

## 2. Görev sahibi ve araştırma
**Luna:** implementasyon, kaynak doğrulama, test, audit, düzeltme, commit. **OpenCode HY4 Flash:** Yok. Araştırma gerekiyorsa batch ID, command ID listesi, kaynak ve field-level evidence zorunlu; sonuçları Luna onaylamadan üretime almaz.

## 3. Uygulama işleri
command_pane.py sağ tık EVT_TREE_ITEM_MENU/uygun native event ile clicked item seç; boş alanda global menü. Collapse All, Expand All, Collapse/Expand Branch, Copy Command; Insert Command ve Insert with Edit ileriki motorla bağlanacak; geçici menü eylemleri çalışmıyorsa disable. Node tipi ile enable/disable. Koşulsuz ExpandAll kaldır; ilk açılış makul seviye, state stable ID ile saklanır, arama auto expand yalnız match ancestor, search clear state restore, collapse seçimi ve detay stale kalmasın. Dil/theme ve platform farkı; mevcut filtre ve double click korunur. 5000 limiti W16 ile çözülene dek görünür count/truncation uyarısı. Child: global actions; branch/context; state/search.

## 4. Doğrulama ve kabul testleri
Native wx sağ tık root/category/leaf/empty, expand collapse all, clicked item vs selected, search clear, localization, no stale insert, large tree behavior.

Ek olarak ortak Ruff, diff check, ilgili regresyon, full suite ve audit kapıları uygulanır. Test iddiası gerçek exit code/log ile desteklenir; SKIP/NOT_RUN ayrı.

## 5. Kapanış / son durum
Çalışan native menü, seçim doğru, ağaç durumu korunur, görünmeyen veri gizlenmez.

Luna wave raporuna başlangıç/son SHA, child commit listesi, değişen dosyalar, kaynak ve kapsam sayıları (varsa), test ve audit sonucu, bilinen engeller, kalan işler ve sonraki wave'i yazacak. `../templates/WAVE_REPORT.md` ve `../templates/AUDIT.md` kullan. Yalnız ilgili dosyaları stage et; her tamamlanan child commit, ana kapanış commit, STATUS güncelle. Commit yoksa wave PASS değil. Push/merge yok.
