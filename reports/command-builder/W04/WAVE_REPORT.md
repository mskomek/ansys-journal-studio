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

## 2026-12-21 Tur 9 — SAVE / RESUME filename fields (W04-C37)

**PASS for the added SAVE/RESUME render scope.** The official [MAPDL 25.2 SAVE](https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/ans_cmd/Hlp_C_SAVE.html) and [RESUME](https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/ans_cmd/Hlp_C_RESUME.html) pages define the fields, `Fname` path limit of 248 characters, eight-character `Ext`, SAVE `ALL`/`MODEL`/`SOLU` modes, and RESUME `NOPAR` and `KNOPLOT`. [Command Characteristics 1.3.7](https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/ans_cmd/Hlp_C_CH1_3.html) requires single quotes around file or directory names containing spaces and documents `%` parameter substitution. The serializer quotes spaces and rejects commas, `!`, `$`, `%`, controls, both quote marks, wildcard markers, non-ASCII input, and oversized names/extensions. `Ext` also rejects path separators. Only the evidenced `Fname` and `Ext` fields on `SAVE` and `RESUME` use this serializer. It performs no path existence check or file operation.

Golden outputs cover a spaced filename for both commands. Negative tests cover unsafe delimiters, controls, quotes, Unicode, length limits, and extension path separators for both commands. Focused native Windows `.venv` `tests/test_command_render.py`: **50 passed**; Ruff passed. The 51 default-renderable count is unchanged: SAVE/RESUME still need explicit `Fname`/`Ext` inputs because those defaults are contextual, and RESUME's `KNOPLOT` default remains unknown. No ANSYS executable was run; runtime remains `NOT_RUN`.

## 2026-12-21 Tur 9 follow-up — stale MAPDL regression expectation (W04-C41)

The first full-suite pass found one older MAPDL core-signature assertion that
still expected SAVE/RESUME string fields to be unsupported. It now asserts the
exact newly supported output for each command. The combined focused renderer
and MAPDL core-signature selection passed **53 tests**; Ruff passed. The
original full-suite failure log is retained in the round 9 evidence folder;
the final full-suite rerun is recorded by W20.

## 2026-12-21 Tur 9 follow-up — unsafe extension cases (W04-C42)

The second-pass review expanded the negative matrix to run comma, `!`, `$`,
`%`, quotes, line breaks, controls and separators through both `Fname` and
`Ext` on both commands. The focused renderer and MAPDL core-signature selection
passed **69 tests**; Ruff passed. No production behavior changed in this
follow-up.
