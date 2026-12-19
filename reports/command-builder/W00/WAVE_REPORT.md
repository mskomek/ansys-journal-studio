# W00 — Baseline

Status **PARTIAL**. Local baseline measured. HY4 web access could not be verified.

- Starting commit `4c3dbf919035104e2e6e526c1fb13a8433f11898`, branch
  `codex/ansys-command-builder-waves`.
- Windows, Python 3.12.4, wxPython 4.4.0. Native wx smoke included in the full suite.
- `python -m pytest -q` before changes 99 passed, exit 0.
- `ruff check .` exit 0. Plugin export exit 0.
- Baseline screenshot `baseline-welcome.png` was rendered from the actual frame
  with an isolated configuration. SHA-256
  `3f3375a99d0ad558200d0a29eb25e21261bb1d7cc531f9e4f4cbceec51f7393e`.
- Native measurement, 4,882 records, one load and one tree build, 20 filter/tree
  samples. JSON load 25.21 ms, tree build 233.08 ms, filter/tree p95 3481.04 ms.
  These are local measurements and include synchronous tree reconstruction.
- `inventory.json` records the literal comparison with the archived 2025 R2
  path list, SHA-256 `730b206941859bef9ff495d3ec5e09057daa105699c8eadb255d9042024c6cc8`.
  All 4,882 paths match. Official inventory completeness remains unverified.
  The [2025 R2 official index](https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/flu_tcl/flu_tcl.html)
  was opened and lists separate Meshing and Solution sections. Individual paths,
  prompts and defaults were not verified by this index.

## Scope and findings

| Surface | Observed scope |
| --- | --- |
| GUI selectors | Fluent, MAPDL, Workbench, CFX, ICEM; releases 24.2, 25.1, 25.2, 26.1 |
| Browser registry | Fluent 25.2 TUI only; 4,882 unknown mode, unverified, no parameters or source URLs |
| Registry shape | 4,882 unique IDs and scoped paths, 660 trailing slash paths; command/menu classification unknown |
| Core Fluent catalog | 107 paths, 64 literal overlaps with browser |
| Core MAPDL catalog | 162 curated entries, no MAPDL browser records |
| Other products | No browser inventory; selector availability does not establish support |

The toolbar and lifecycle are in `gui/chrome.py` and `gui/frame.py`.
The browser is in `gui/command_pane.py`, loading in `gui/frame_commands.py`.
The browser currently rebuilds and expands the tree synchronously and slices at
5,000 entries. The standalone linter and plugin exporter remain separate.

## Research gate

OpenCode v2.4.1 listed `opencode/hy4-flash-free`. A standalone probe with a
research-only agent denying all actions except web search and the specified
OpenCode documentation URL returned HTTP 429, free usage limit reached.
No web tool invocation succeeded. No paid model or other model was substituted.
The probe output is local scratch evidence. Retry after the provider limit resets.

## Audit

Second-pass review confirmed the baseline registry has no structured parameters
or per-record source URLs. The archived path list is not an official complete
command inventory. No runtime verification was performed. Local AWP_ROOT252 and
the Fluent executable were present; licence availability was not checked.
W01–W05 may proceed independently of the research gate.
