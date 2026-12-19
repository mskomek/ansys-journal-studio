# W20 — Luna bağımsız final audit, düzeltmeler ve teslim

## 1. Amaç ve başlangıç koşulu
Bağımlılıklar: W00–W19; blockers allowed for reporting not GO. Önce `../EXECUTION_PROTOCOL.md` ve `../RESEARCH_PROTOCOL.md` oku. Gerçek HEAD ve mevcut implementasyonu yeniden incele. Bağımlılık eksikse bu wave'in bağımsız alt işlerini ayır, kalanları BLOCKED olarak raporla. Başlangıçta STATUS ve ilgili önceki wave raporunu kontrol et.

## 2. Görev sahibi ve araştırma
**Luna:** implementasyon, kaynak doğrulama, test, audit, düzeltme, commit. **OpenCode HY4 Flash:** HY4 only targeted source retrieval if requested by Luna; audit itself Luna. Araştırma gerekiyorsa batch ID, command ID listesi, kaynak ve field-level evidence zorunlu; sonuçları Luna onaylamadan üretime almaz.

## 3. Uygulama işleri
Fresh Luna review context if possible: compare actual branch against baseline, inspect all commit diffs, test logs, registry coverage, source truth, default handling, workflow order, native UI, unsaved lifecycle, packaging/plugin, security/license and evidence consistency. Re-run full tests on actual final source; sample command generation with both buttons, English/Turkish, all product selectors. Review actual CI if available; local skip not CI. Severity findings, fix child waves, rerun and re-audit. Final acceptance matrix maps user requirements 1–5 and extra decisions to commits, evidence, counts. Record remaining unresolved IDs, source/licensing/runtime gaps, next steps. Final commit includes report and STATUS; no merge/push/tag/release without explicit authority.

## 4. Doğrulama ve kabul testleri
Final Ruff/full pytest, native wx, wheel/plugin, source audit, diff --check, clean status, commits list and hashes; runtime matrix independently reviewed.

Ek olarak ortak Ruff, diff check, ilgili regresyon, full suite ve audit kapıları uygulanır. Test iddiası gerçek exit code/log ile desteklenir; SKIP/NOT_RUN ayrı.

## 5. Kapanış / son durum
Final report with OFFLINE_EDITOR_GO/NO-GO and ANSYS_RUNTIME_GO/PARTIAL/NO-GO separately, all claims evidenced; local commit and handoff prompt for unresolved work.

Luna wave raporuna başlangıç/son SHA, child commit listesi, değişen dosyalar, kaynak ve kapsam sayıları (varsa), test ve audit sonucu, bilinen engeller, kalan işler ve sonraki wave'i yazacak. `../templates/WAVE_REPORT.md` ve `../templates/AUDIT.md` kullan. Yalnız ilgili dosyaları stage et; her tamamlanan child commit, ana kapanış commit, STATUS güncelle. Commit yoksa wave PASS değil. Push/merge yok.
