from ansys_journal_studio.core.commands.coverage import coverage_report
from ansys_journal_studio.core.commands.migration import migrate_registry
from scripts.report_command_coverage import fluent_official_paths
from scripts.plan_command_research import research_packets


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


def test_documented_menus_do_not_require_executable_signatures():
    rows = migrate_registry({"schema_version": 1, "commands": [
        {"command_id": "menu", "product_id": "fluent", "version_id": "25.2",
         "mode_scope": "meshing", "language": "tui", "command_path": "/menu/"},
    ]})["commands"]
    rows[0].update(kind="menu", verification_status="documented",
                   sources=[{"source_id": "s", "url": "https://example.org", "release": "25.2"}],
                   field_evidence=[{"field": "kind", "source_id": "s", "level": "documented",
                                    "locator": "fixture"}])
    assert coverage_report(rows)["unresolved"] == []
    assert research_packets(rows) == {}


def test_inline_examples_do_not_count_as_default_complete_signatures():
    from ansys_journal_studio.core.commands.packs import load_pack

    rows = load_pack("fluent", "25.2")["commands"]
    summaries = coverage_report(rows)["scopes"]
    assert sum(s["documented_inline_examples"] for s in summaries) == 4
    assert sum(s["default_renderable"] for s in summaries) == 1


def test_fluent_official_denominator_separates_shared_paths():
    inventory = {"paths": {
        "/mesh/build": [{"mode_scope": "meshing"}],
        "/solve/run": [{"mode_scope": "solution"}],
        "/file/read": [{"mode_scope": "meshing"}, {"mode_scope": "solution"}],
    }}
    assert fluent_official_paths(inventory) == {
        "meshing": {"/mesh/build"},
        "solution": {"/solve/run"},
        "all": {"/file/read"},
    }
