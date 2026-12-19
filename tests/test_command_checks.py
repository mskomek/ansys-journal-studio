from ansys_journal_studio.core.commands.lint import check_command_lines


def record():
    fields = ["extensions.single_line", "prompts", "command_path", "parameters.n.type",
              "parameters.n.constraints", "parameters.n.required", "parameters.n.default"]
    return {
        "product_id": "fluent", "version_id": "25.2", "mode_scope": "all", "language": "tui",
        "command_path": "/example/set", "kind": "executable", "parameter_status": "complete",
        "verification_status": "documented", "extensions": {"single_line": True},
        "parameters": [{"name": "n", "type": "integer", "required": True,
                        "default": {"kind": "required"}, "constraints": {"min": 0}}],
        "prompts": [{"id": "n", "parameter": "n"}], "prompt_start": "n",
        "sources": [{"source_id": "test", "url": "https://example.org/test"}],
        "field_evidence": [{"field": field, "source_id": "test", "level": "documented"}
                           for field in fields],
    }


def test_checks_are_scoped_and_conservative():
    text = '; comment\n/example/set 2\n/example/set -1\n/example/set (expression)\n'
    findings = check_command_lines(text, [record()], version="25.2", mode="all")
    assert [(item.code, item.line, item.column) for item in findings] == [
        ("COMMAND_VALUE_INVALID", 3, 14)
    ]
    assert not check_command_lines(text, [record()], version="26.1", mode="all")


def test_missing_is_advisory_and_unknown_metadata_is_skipped():
    row = record()
    findings = check_command_lines("/example/set\n/other\n", [row], version="25.2", mode="all")
    assert findings[0].code == "COMMAND_ARGUMENT_MISSING"
    assert findings[0].severity.value == "info"
    row["verification_status"] = "unknown"
    assert not check_command_lines("/example/set -1", [row], version="25.2", mode="all")
