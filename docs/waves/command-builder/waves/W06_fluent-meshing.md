# W06 — Fluent Meshing 25.2 tam envanter ve parametre araştırması

## 1. Amaç ve başlangıç koşulu
Bağımlılıklar: W03,W04; GUI W05 ile entegrasyon. Önce `../EXECUTION_PROTOCOL.md` ve `../RESEARCH_PROTOCOL.md` oku. Gerçek HEAD ve mevcut implementasyonu yeniden incele. Bağımlılık eksikse bu wave'in bağımsız alt işlerini ayır, kalanları BLOCKED olarak raporla. Başlangıçta STATUS ve ilgili önceki wave raporunu kontrol et.

## 2. Görev sahibi ve araştırma
**Luna:** implementasyon, kaynak doğrulama, test, audit, düzeltme, commit. **OpenCode HY4 Flash:** HY4: watertight, fault-tolerant, 2D, manual, workflow task API ile TUI ayrımı; her command ID batch. Araştırma gerekiyorsa batch ID, command ID listesi, kaynak ve field-level evidence zorunlu; sonuçları Luna onaylamadan üretime almaz.

## 3. Uygulama işleri
W00 inventory'den meshing mode kayıtlarını ayır; mode unknown kayıtlar araştırılarak çözülür. Resmî 2025 R2 TUI/meshing workflow ve migration kaynakları; geometry import, repair, sizing, surface mesh, describe geometry, boundaries, regions, boundary layers, volume mesh, quality, improve/export, switch mode; alternatif workflow sıraları ve optional steps. Her komutun exact prompt order/branch, units, defaults/provenance, zone/geometry context, aliases, headless; PyFluent task API için dil ayrı. Menu/group nodes executable değil. Luna batch çıktısı crosscheck, registry patch, fixture ve docs; source gaps ayrı. Workflow ordering evidence W13'e aktar. Child per 15–40 kayıt/iş akışı; coverage reconciliation.

## 4. Doğrulama ve kabul testleri
Her batch schema/renderer tests; representative geometry→sizing→surface→volume fixtures; wrong mode rejection, optional stages, missing geometry inputs; full inventory counts and source sampling.

Ek olarak ortak Ruff, diff check, ilgili regresyon, full suite ve audit kapıları uygulanır. Test iddiası gerçek exit code/log ile desteklenir; SKIP/NOT_RUN ayrı.

## 5. Kapanış / son durum
Fluent Meshing 25.2 tüm kapsam ID disposition; verified vs unknown sayısı, executable readiness açık; araştırılmamış satır yoksa inventory gate.

Luna wave raporuna başlangıç/son SHA, child commit listesi, değişen dosyalar, kaynak ve kapsam sayıları (varsa), test ve audit sonucu, bilinen engeller, kalan işler ve sonraki wave'i yazacak. `../templates/WAVE_REPORT.md` ve `../templates/AUDIT.md` kullan. Yalnız ilgili dosyaları stage et; her tamamlanan child commit, ana kapanış commit, STATUS güncelle. Commit yoksa wave PASS değil. Push/merge yok.
