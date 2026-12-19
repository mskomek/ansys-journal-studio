# Continuation audit — 2026-12-19

**PARTIAL**. The audited implementation is `599c0d8d9cc82e69ca35664251612a9c5a8800d8`.
This is a same-agent second pass. The full requested command and workflow scope
remains incomplete.

## Acceptance

| Area | Result |
| --- | --- |
| New Document left of Open | PASS, native GUI regression |
| Command Browser Expand/Collapse All | PASS, native GUI regression |
| Insert Command and Insert with Edit | PASS for supported documented signatures and draft handling |
| All parameters and defaults | PARTIAL, 11 complete signatures across the catalog |
| Product workflow hierarchy | PARTIAL, 16 guide references and two mapped workflows |
| Offline packaging and plugin contract | PASS for the implemented contract |
| Licensed ANSYS execution | NOT_RUN, local license and authorization unverified |

The installed catalog contains 6,259 records across 14 product packs. Five
complete signatures plus five attribute/processor signatures and one System
Coupling signature account for the 11 complete records. Ten render with
documented defaults. The System Coupling signature requires an explicit
interface. There are 6,234 unresolved records, excluding documented menus.
There are 21 documented literal defaults across complete and partial records.
No record is runtime-verified.

## Evidence and limitations

- The [MAPDL 2025 R2 dictionary](https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/ans_cmd/Hlp_C_CmdTOC.html)
  yielded 1,370 unique command-shaped linked labels. The original 162 paths
  matched 157 labels. The indexed catalog now matches all 1,370 and retains
  five local-only paths. External links, nonmatching labels and alias
  resolution are outside this denominator. The source digest and lists are
  recorded in `W09/dictionary-comparison-installed.json`.
- The [Fluent 2025 R2 text command list](https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/flu_tcl/flu_tcl.html)
  was checked for selected file, mesh and solve chapters. Their 1,305 unique
  parsed headings match local paths. The comparison does not establish
  complete TUI coverage, prompt order or runtime behavior. See
  `W06/chapter-comparison-solve.json`.
- Fluent has 95 meshing and 34 solution records with documented path and kind
  evidence. The other 4,753 paths retain unknown mode. One partial literal
  default is documented. The source pages do not establish complete TUI
  prompt sequences for these records.
- MAPDL has 10 complete and 13 partial signatures. Context-dependent and
  unreviewed fields remain incomplete. The two System Coupling records include
  one complete keyword signature requiring user input.
- The product guide references cover specific examples and guide sections.
  They do not constitute complete command inventories. The mapped MAPDL and
  Fluent workflows contain selected commands and alternatives.
- Source rights remain unverified. No proprietary manual text is included.
  No full official denominator is claimed for Fluent or the other products.

## Research transport

OpenCode was invoked with `opencode-go/hy4-flash` in standalone mode.
The locally listed model ID was checked. The research-only agent denied all
actions except web search and Ansys web fetch. Public command IDs and paths
were supplied. Source claims were independently checked against the linked
release documentation before promotion.

| Research output | Log SHA-256 |
| --- | --- |
| Fluent initialization, 16 records with unknown signatures | `2b0dcf30f391e87d6fd9fed817d294fa29f0552fb6261de48e8bc86886aa4270` |
| MAPDL analysis, 16 candidate records | `73116c868054fa6be4360bad816af007577734baf25988fe7db79b6cdc29a0e0` |
| Fluent meshing 0017 | `abab18e50d46e40cd02ecfda2a97b2c918cd29baa259526e7a059b4712c9e9fc` |
| Fluent meshing 0022 | `adb1099e5c13bd78eea1aa180151ca5f14232231b05adb5de69b9357103d7e30` |
| Fluent file 9001 | `25c04b77e4657a048ab0c7184813228fa3e6add1578e822672ae326273df55f9` |
| Watertight guide, incomplete JSON | `d738a8d051922729cab7bb8451e5c1334fae6f789a55772477d86af79a719259` |
| Mechanical products, first response | `e1d741b3e640937f3f7928331dd4ad7a267a0ecdd52bf335b62a49e9ec5c2d70` |
| Mechanical products, retry | `543f0b2b9c91e86a61aee31654f096a6052bacfc1fffa9375124d199c05c8e6c` |
| CFD products | `0be305799f0ff9a24400fb807f8a1458a15351e86176b4a37609a9b5507e6158` |
| Electronics and coupling, incomplete JSON | `91807f2be05fd3aeb12d291451197251e0b766fa29a65322bb48fd71d9d084ad` |
| MAPDL workflow | `a8ab1f94b93c23fd7b4994e644fe358a8bef8a04350e47cac71bb737b881389e` |
| Fluent solution workflow | `894c63bf8d1c73706d0a85a689f314fd2924518df0e58262b4eead2e8035e02e` |

The MAPDL packet's generic PDF references were insufficient for promotion.
Individual command pages were opened to verify the promoted fields. The
Fluent packet returned generic sources and unknown signatures. Its path and
mode classifications were checked against Chapter 12. Raw model logs stay
outside the repository.

## Verification

- Windows Python 3.12 and native wxPython, `python -m pytest -q`, 198 passed,
  exit 0. Log SHA-256
  `4c02c8ed3efecacfa731a27923859f806b4efc9f2c5b0825d440e6f656487aea`.
- The earlier run had 190 passed and one failure in incomplete overlay
  validation. The missing-key handling was corrected in `ca5926a`.
- `ruff check .` and `git diff --check` passed.
- Offline wheel build and isolated installation passed. Wheel SHA-256
  `8bf5dee994eba940eb53852021551612c8d5d7ae18d51952c69353ae46044e4c`.
  Installed loading and `TYPE,1` rendering passed.
- Plugin export passed. Remote CI and real solver execution were NOT_RUN.

## Open findings

Full command signatures, actual prompt order, additional product inventories
and source rights remain unresolved. A local executable alone does not
establish a valid license or permission to consume it. No ANSYS process,
cluster, SSH or license change was used for runtime verification.

**OFFLINE_EDITOR_NO-GO** for the complete requested scope.
**ANSYS_RUNTIME_NO-GO** until authorized local runtime evidence is available.
Continue the 197 planned research packets from
`W06/research-packet-index-v7.json`, prioritizing source-backed signatures.
