# W04 — Parametre, prompt ve journal render motoru

Status **PASS** for the shipped offline render scope. Starting HEAD
`6118c6ff26c8a1743177df497453700e521517ce`. The independent child closure
commit is recorded in the Tur 6 W20 audit.

The current checksum-validated shipped catalog contains 7,194 command records.
It has 97 complete signatures with source evidence; 51 render from documented
defaults and 46 correctly require explicit values. `tests/fixtures/shipped_command_render_golden.json`
records exact output, resolved-value provenance and source IDs for all 51
default-renderable commands. Native renderer tests check deterministic output,
no record mutation, signature evidence and fail-closed behavior for incomplete
or unresolved signatures. Documented partial examples remain separately
classified and do not count as complete signatures.

Focused Windows `.venv` renderer and coverage tests: **10 passed**. Ruff and
`git diff --check` passed for this child. No ANSYS process was run; that remains
the W19 gate. Expression rendering, APDL string fields and any unsupported
serializer remain rejected until their syntax has source evidence.

## 2026-12-21 Tur 8 — MAPDL `/TITLE` text

**PASS for W04-C34.** The MAPDL 25.2 `/TITLE` page returned HTTP 200 directly
without a redirect. Its body SHA-256 is
`ee2faec78f375962fce607d671262077aee6e84b559c1efb329164c981b0533d`. The APDL
serializer now emits a safe title as unquoted text, preserves spaces, and
rejects line breaks, command separators, parameter-expansion markers, quotes,
non-ASCII input and strings longer than the documented 72 characters. Other
APDL string/path fields remain unsupported. The serializer unit regression
passed; actual MAPDL execution remains `NOT_RUN`.

The W09 round-8 overlay adds 16 MAPDL signatures. The shipped catalog now has
97 complete signatures; 51 render from documented defaults, including five
new MAPDL golden outputs. Other complete signatures still require explicit
values or use unsupported string/path fields.
