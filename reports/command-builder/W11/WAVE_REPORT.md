# W11 — Product research gate

Status **BLOCKED** for CFX, CFD-Post, ICEM CFD and TurboGrid. No version-matched command inventory and
field-level prompt evidence were established for this scope. Existing linter
dialect support does not establish a complete browser inventory.

The required OpenCode HY4 Flash research probe returned HTTP 429 in W00.
No alternate model was used. No command, default or workflow order was inferred.

## Continuation evidence — 2026-12-19

**PARTIAL**. Child 763fa68 added source-linked CFX, CFD-Post, ICEM and TurboGrid guide references.

The references describe selected workflows. No command inventory or executable signatures are asserted for these products.

## 2026-12-20 — CFD-Post continuation

**PARTIAL**. `2952377` added documented `>print` syntax and its HARDCOPY
precondition. `6d787d6` added `>chart` with a required object name. Both
adapters accept a conservative filename or identifier subset. `b1bf00a`
recorded `>import`, `>export`, `>calculate` and `>delete` as partial and exposed
their documented fields for browser search. Their signatures cannot be rendered.

The official 25.2 sources and research log are listed in W06. CFD-Post now has
10 documented paths and 6 complete signatures. The official total remains
unknown. Singleton settings, full import and deletion semantics, other products
and runtime behavior remain unverified. `pytest-cfdpartial-ui.log` passed 265
tests. Ruff and diff checks passed. See `AUDIT-20261220-cfdpost.md`.

## 2026-12-20 — ICEM continuation

**PARTIAL**. W11-C09 added geometry Tcl serialization and two documented
geometry actions. W11-C10 indexed 799 headings from seven selected 25.2
Programmer's Guide pages. W11-C11 exposed source argument notation and bracket
defaults as read-only reference details. W11-C12/C13 added geometry and
unstructured mesh file actions.

Six signatures are complete within the supported Tcl value subset. Paths must
be absolute and use forward slashes. Tcl interpolation and unsupported quoting
are rejected. Positional omissions must be trailing. The remaining 793 heading
records have no verified executable signatures. Export and blocking semantics,
aliases and obsolete entries require further review. No ICEM runtime was run.
See `AUDIT-20261220-icem.md` and W06/W17 for source scope and counts.

## 2026-12-20 — TurboGrid continuation

**PARTIAL**. W11-C15/C16 added documented mesh, export, state and session
actions. C17 classified `>savemesh` as a documented subset because a batch
example uses an additional `onefile` field. Its complete semantics remain
unverified. C18 added print, chart, delete and session stop, and retained
calculate, readstate and session start as partial references.

The pack contains 13 action records, 9 complete signatures and one documented
action subset. The CCL object/parameter inventory remains incomplete. The
batch example workflow maps mesh and save in the documented order. Source
details are in W06 and `AUDIT-20261220-turbo.md`. Runtime remains NOT_RUN.

## 2026-12-21 Tur 5 — çoklu sürüm ve API doğrulaması

**PARTIAL.** CFX/CFX-Pre, CFD-Post, ICEM CFD ve TurboGrid için 24.2, 25.1, 25.2 ve 26.1 sürümlerini kapsayan 16 satırda sürüm etiketli resmî kaynaklar doğrudan açıldı. HTTP yanıtı, başlık, varsa ürün/sürüm meta verisi, gövde boyutu ve SHA-256 `official-source-diff.json` dosyasında. Bunlar seçilmiş kılavuz bölümleridir; tüm komut/CCL envanteri değildir.

PyCFX `ansys-cfx-core` 0.6.0 ve PyTurboGrid `ansys-turbogrid-core` 0.9.7 PyPI JSON'da doğrulandı. PyCFX kararlı dokümanları 0.6.0; TurboGrid kararlı dokümanları 0.9.4. PyCFX kurulumu CFX 2025 R2 SP3 ve sonrasını, API referansı CFX 2027 R1 dokümantasyon hedefini belirtiyor. PyTurboGrid README'si TurboGrid 2023 R2 ve sonrasını destekliyor. PyCFX'teki `PostProcessing` CFD-Post tarafını kapsıyor; ayrı bir CFD-Post adlı paket iddiası yok. ICEM için Tcl kılavuzları açıldı, PyAnsys Python paketi aranan resmî kaynaklarda doğrulanmadı.

Seçilmiş sürüm farkları release-note sayfa lokatörleriyle kaydedildi: CFD-Post 25.1 ve 25.2 notları yeni özellik/iyileştirme olmadığını söylüyor; TurboGrid 25.1/25.2 ve CFX/ICEM 26.1 notları belirli GUI veya ürün davranışı eklerini listeliyor. Bunlar CCL sözdizimi farkı olarak sunulmuyor. Komut imzaları, varsayılanlar ve gerçek ANSYS çalıştırması `NOT_RUN`.
