# W10 — Mechanical, Workbench, SpaceClaim/Discovery, DesignModeler

## 1. Amaç ve başlangıç koşulu
Bağımlılıklar: W03,W04. Önce `../EXECUTION_PROTOCOL.md` ve `../RESEARCH_PROTOCOL.md` oku. Gerçek HEAD ve mevcut implementasyonu yeniden incele. Bağımlılık eksikse bu wave'in bağımsız alt işlerini ayır, kalanları BLOCKED olarak raporla. Başlangıçta STATUS ve ilgili önceki wave raporunu kontrol et.

## 2. Görev sahibi ve araştırma
**Luna:** implementasyon, kaynak doğrulama, test, audit, düzeltme, commit. **OpenCode HY4 Flash:** HY4 per product/release: official scripting/API reference, recorder and workflows. Araştırma gerekiyorsa batch ID, command ID listesi, kaynak ve field-level evidence zorunlu; sonuçları Luna onaylamadan üretime almaz.

## 3. Uygulama işleri
Inventory existing dialects and official public command/API scope; no assumption all Python methods executable stand-alone. Mechanical model/tree, mesh, analyses, loads, solution/results; Workbench systems, cells, links, parameters, updates, embedded journals; SpaceClaim/Discovery geometry/document/repair/export; DesignModeler sketch/features/boolean/export. Python object receiver, required context, namespaces/version, named/positional args, enum, API vs UI recorder distinctions; DesignModeler JScript if actual dialect. Source and runtime context required. Define bounded command universe (public scripting actions available for journal, not every private API). Child per product and stage.

## 4. Doğrulama ve kabul testleri
Python escaping & call templates, JScript verified syntax, unavailable receiver/context fails, Workbench embedded dialect handling, API version selection, existing lint fixtures.

Ek olarak ortak Ruff, diff check, ilgili regresyon, full suite ve audit kapıları uygulanır. Test iddiası gerçek exit code/log ile desteklenir; SKIP/NOT_RUN ayrı.

## 5. Kapanış / son durum
Each product has documented inventory denominator, stage map, verified command records and explicit unsupported remainder.

Luna wave raporuna başlangıç/son SHA, child commit listesi, değişen dosyalar, kaynak ve kapsam sayıları (varsa), test ve audit sonucu, bilinen engeller, kalan işler ve sonraki wave'i yazacak. `../templates/WAVE_REPORT.md` ve `../templates/AUDIT.md` kullan. Yalnız ilgili dosyaları stage et; her tamamlanan child commit, ana kapanış commit, STATUS güncelle. Commit yoksa wave PASS değil. Push/merge yok.
