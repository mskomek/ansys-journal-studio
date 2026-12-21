# W12 — Product research gate

Status **BLOCKED** for AEDT, AQWA, Motion and System Coupling. No version-matched command inventory and
field-level prompt evidence were established for this scope. Existing linter
dialect support does not establish a complete browser inventory.

The required OpenCode HY4 Flash research probe returned HTTP 429 in W00.
No alternate model was used. No command, default or workflow order was inferred.

## Continuation evidence — 2026-12-19

**PARTIAL**. Children c337e62, 2e28406 and 9035947 added System Coupling, AEDT, AQWA and Motion references and two System Coupling records. One keyword signature is complete.

The complete signature requires an explicit interface. Other product command inventories and full coverage remain unresolved.

## 2026-12-20 — System Coupling continuation

**PARTIAL**. W12-C04/C05 added four scoped example forms across three
new records and the existing transfer record. The full signatures and
defaults remain unknown. The original developer reference redirected
during verification. See `AUDIT-20261220-system-coupling.md` for the
versioned primary sources and research limitations. W13-C19 maps the
Forte and Fluent example. The full System Coupling inventory remains open.
## 2026-12-20 — Interactive solve commands

W12-C07 adds five documented bare forms. They remain partial because the
complete keyword sets could not be verified against the 25.2 reference.
See `AUDIT-20261220-interactive.md`.

## 2026-12-21 Tur 5 — çoklu sürüm ve API doğrulaması

**PARTIAL.** AEDT, AQWA, Motion ve System Coupling için 24.2, 25.1, 25.2 ve 26.1 sürümlerini kapsayan 16 ürün/sürüm satırı kaydedildi. Doğrudan HTTP yanıtları ve gövde hash'leri `official-source-diff.json` içinde; HTTP 200 dönen iki PyPI HTML `Client Challenge` sayfası erişilebilir doküman sayılmadı.

PyAEDT 1.12.0 sürümlü PyPI JSON ve 1.12.0 kararlı dokümanlarda doğrulandı. Resmî sürüm tablosu AnsysEM 2024 R2 ve 2025 R1 için gRPC desteğini listeliyor; 2025 R2'den itibaren PyEDB gRPC ve 2026 R1'den varsayılan etkinleştirme EDB'ye özgü ifadelerdir. PySystemCoupling 0.13.1 dokümanı System Coupling 2023 R1 ve sonrasını, 2026 R1 API referans tabanını ve `launch(version='252')` örneğini belirtiyor. AQWA ve Motion için ayrı PyAnsys istemci paketi bu arama kapsamında doğrulanmadı; yok oldukları iddia edilmiyor.

Kaynak lokatörleriyle teyit edilen farklar: System Coupling'in 24.2→25.1 Fortran kütüphanesi notlarında API-breaking değişiklik olmadığı ve modifiable özniteliklerin eklendiği belirtiliyor; Motion Python bölümü 25.1/25.2'de 8.22 “User Defined Python Code”, 26.1'de 8.23 “Python-Based User Subroutine” olarak geçiyor; AQWA pre/post-solve bölümü 24.2'de 5.9.1, 26.1'de 5.11.1. Dört sürüm Workbench scripting tablolarında AQWA için JScript listeleniyor. 25.2 System Coupling geçiş sayfası ayrıntı tablosunu içermediği için sürüm alanı farkı çıkarılmadı. Komut imzası/varsayılanları ve ANSYS çalıştırması `NOT_RUN`.
