# W04 — Tur 6 independent second-pass audit

**Decision: PASS** for the shipped offline render contract. Starting HEAD:
`6118c6ff26c8a1743177df497453700e521517ce`.

| Severity | Finding | Evidence and disposition |
| --- | --- | --- |
| High — closed | A complete signature could be present without its source-backed required fields. | The acceptance test checks all 97 complete records for sources and evidence on command path, kind, signature status and prompts. Mutating away command-path evidence makes rendering fail. |
| High — closed | A golden test based only on synthetic examples would not prove the shipped commands render. | The 51-entry golden is generated from checksum-validated shipped packs and compares exact output, provenance and source IDs. Two renders must match, and input records must remain unchanged. |
| High — closed | Unknown or incomplete shipped signatures might become runnable. | Every unresolved non-example record is required to remain blocked. Documented partial examples remain distinct; missing user values still block them. |
| Medium — retained | Static offline output does not establish ANSYS runtime acceptance. | No ANSYS process was run. W19 remains `BLOCKED`; runtime is `NOT_RUN`. |
| Low — retained | Some serializer types and dialect forms remain unsupported. | Unsupported expressions and APDL string fields remain rejected until source evidence supports an adapter. |

Focused native Windows `.venv` command-render and coverage tests: **10 passed**.
Ruff and `git diff --check` passed. Same-agent second pass reviewed the data
counts, test assertions, exact golden contents and scope claims independently
from the implementation edits. Child closure commit is listed by the W20 audit.

## 2026-12-21 Tur 8 — `/TITLE` serializer second pass

**PASS for W04-C34.** The 25.2 reference documents `/TITLE, Title`, a 72
character limit, and parameter substitution with `%` markers. The new adapter
emits safe single-line text directly and rejects delimiters and expansion
markers instead of inventing quoting or escaping. Spaces are preserved. A
focused serializer test passed for accepted text and rejected overlength,
comma, comment, command separator, expansion marker, quote and line-break
inputs. General APDL string and path fields remain unsupported. No runtime
claim is made.

The W09 round-8 golden update was checked against the loaded catalog: 97
complete signatures and 51 default-renderable outputs, with exact text,
provenance and source IDs for the five new default-renderable MAPDL commands.

## Tur 9 — SAVE / RESUME filename serializer

**PASS for the reviewed extension.** The serializer is gated to the
source-evidenced `Fname` and `Ext` fields of `SAVE` and `RESUME`. It quotes
space-containing values and fails closed on command separators, comment and
parameter-substitution markers, quotes, controls, non-ASCII values, excessive
length, and path separators in extensions. Exact output and rejection tests
pass for both commands. SAVE/RESUME default rendering remains blocked by
documented context defaults and the unresolved RESUME `KNOPLOT` default;
explicit-input rendering does not imply default-renderable coverage.

Focused `tests/test_command_render.py`: **50 passed**; Ruff passed. Runtime
execution: `NOT_RUN`.

## 2026-12-21 Tur 8 — W04-C35 catalog boundary recheck

**PASS for the updated shipped render boundary.** The cross-wave W04/W05/W09/
W13/W15/W17 targeted suite passed 76 tests after the MAPDL catalog assertions
were refreshed. The 51-entry golden and 97-record source-evidence check passed;
the five new MAPDL default outputs were included. No ANSYS runtime was run.

## Tur 9 follow-up — W04-C41 regression review

**PASS for the stale expectation repair.** The previous MAPDL core-signature
test now checks exact SAVE and RESUME output rather than the former unsupported
string error. The focused renderer and MAPDL signature selection passed **53
tests**; Ruff passed. The initial full-suite failure is retained as evidence;
final full-suite status is reported by W20.

## Tur 9 follow-up — W04-C42 unsafe extension audit

**PASS.** The negative input matrix now exercises the shared delimiter,
comment, parameter-substitution, quote and control-character rules through
both filename and extension fields on SAVE and RESUME. The focused renderer
and MAPDL signature selection passed **69 tests**; Ruff passed. No serializer
or catalog data changed.
