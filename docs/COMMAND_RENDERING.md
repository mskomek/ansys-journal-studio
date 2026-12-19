# Command rendering

`render_command` validates a record and supplied values, resolves its prompt
graph and returns text, errors, warnings and value provenance. It never
executes code or writes files. Missing evidence, unknown defaults, unsupported
syntax and invalid values block output. Suggested values require explicit input.

The renderer requires evidence for the path, kind, signature completeness,
prompt order, parameter types and any literal default it uses. Python and
Scheme positional calls additionally require `extensions.call_style` evidence.
TUI list repetition requires an evidenced `extensions.tui_list_terminator`.
APDL currently supports numeric and token fields. Unsupported types and
ambiguous escaping fail closed.

The [Fluent 2025 R2 Text Prompt System](https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/flu_tcl/tgd_user_tui_prompt.html)
documents numeric, boolean, string, filename and list input conventions.
The [MAPDL 2025 R2 /BATCH reference](https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/ans_cmd/Hlp_C_BATCH.html)
shows a comma-delimited command form. These general syntax references do not
verify individual shipped commands. Renderer tests use synthetic records.
