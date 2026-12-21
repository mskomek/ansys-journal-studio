# W11 — Continuation second pass

**PARTIAL**. Child `763fa68` adds selected 25.2 guide references for CFX,
CFD-Post, ICEM and TurboGrid. Source URLs and locators are included in each
pack.

The references support the displayed guide sections. Command inventories,
parameter defaults and executable signatures remain unverified.

## 2026-12-21 Tur 5 — bağımsız ikinci geçiş

**PASS for selected source evidence; W11 overall remains PARTIAL.** Reviewed all 16 release rows, direct source response metadata, PyCFX/PyTurboGrid package-vs-product version separation, and five release-note summaries. The source evidence supports the listed product and release metadata. The PDF statements are scoped to their release-note sections; no CCL/signature change was inferred from GUI or feature notes.

Three PyPI HTML responses titled `Client Challenge` were excluded as package evidence. PyPI JSON was used. One official Ansys blog URL returned HTTP 301; the Synopsys destination was directly checked in the source capture. No runtime or complete inventory is claimed. Targeted regression coverage is in `tests/test_w11_version_evidence.py`.
