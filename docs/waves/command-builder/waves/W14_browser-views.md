# W14 — Workflow / Command Tree / A–Z ve filtre arayüzü

## 1. Amaç ve başlangıç koşulu
Bağımlılıklar: W02,W05,W13. Önce `../EXECUTION_PROTOCOL.md` ve `../RESEARCH_PROTOCOL.md` oku. Gerçek HEAD ve mevcut implementasyonu yeniden incele. Bağımlılık eksikse bu wave'in bağımsız alt işlerini ayır, kalanları BLOCKED olarak raporla. Başlangıçta STATUS ve ilgili önceki wave raporunu kontrol et.

## 2. Görev sahibi ve araştırma
**Luna:** implementasyon, kaynak doğrulama, test, audit, düzeltme, commit. **OpenCode HY4 Flash:** Yok; araştırma sonuçları W13. Araştırma gerekiyorsa batch ID, command ID listesi, kaynak ve field-level evidence zorunlu; sonuçları Luna onaylamadan üretime almaz.

## 3. Uygulama işleri
Default Workflow mode; native hierarchy as original TUI/API segments, A–Z alternative. Product/release/mode/dialect selector consistent with active editor; show catalog availability and counts, verified/unknown/headless filter, search across path/name/description/parameter/category without losing stable selection. Persist sort/expanded state keyed context and locale-independent IDs. Unknown/multiple memberships visibly distinguish. Toolbar selection events wired; per-tab context changes correct; prevent wrong-version insertion. Context menu works in all modes. Child: tree view model; selectors; search/filter; state/i18n.

## 4. Doğrulama ve kabul testleri
Native wx all 3 views, same IDs, deterministic tree, product/release change, empty results, search clear, duplicate membership, menu all modes, preference migration.

Ek olarak ortak Ruff, diff check, ilgili regresyon, full suite ve audit kapıları uygulanır. Test iddiası gerçek exit code/log ile desteklenir; SKIP/NOT_RUN ayrı.

## 5. Kapanış / son durum
Workflow-first browser; all original records reachable; correct active context.

Luna wave raporuna başlangıç/son SHA, child commit listesi, değişen dosyalar, kaynak ve kapsam sayıları (varsa), test ve audit sonucu, bilinen engeller, kalan işler ve sonraki wave'i yazacak. `../templates/WAVE_REPORT.md` ve `../templates/AUDIT.md` kullan. Yalnız ilgili dosyaları stage et; her tamamlanan child commit, ana kapanış commit, STATUS güncelle. Commit yoksa wave PASS değil. Push/merge yok.
