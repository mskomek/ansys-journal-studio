from ansys_journal_studio.core.commands.coverage import coverage_report
from ansys_journal_studio.core.commands.migration import migrate_registry


def test_unknown_denominator_is_not_zero_or_complete():
    rows = migrate_registry({"schema_version": 1, "commands": [
        {"command_id": "a", "product_id": "fluent", "version_id": "25.2",
         "mode_scope": "unknown", "language": "tui", "command_path": "/a"}
    ]})["commands"]
    report = coverage_report(rows)
    assert report["scopes"][0]["official_denominator"] is None
    assert report["scopes"][0]["default_renderable"] == 0
    assert report["unresolved"][0]["command_id"] == "a"
    scope = ("fluent", "25.2", "unknown", "tui")
    summary = coverage_report(rows, {scope: ["/a", "/b"]})["scopes"][0]
    assert summary["official_denominator"] == 2
    assert summary["missing_official_paths"] == 1
