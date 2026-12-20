"""Verify documented inline examples without claiming native prompt defaults."""

from ansys_journal_studio.core.commands.packs import load_pack
from ansys_journal_studio.core.commands.render import render_command
from ansys_journal_studio.core.commands.workflows import project_workflows
from ansys_journal_studio.gui.command_edit_model import active_names


def test_fluent_inline_examples_require_explicit_values():
    rows = {r["command_path"]: r for r in load_pack("fluent", "25.2")["commands"]}
    cases = [
        ("/file/read-case", {"FileName": "case files/a.cas.h5"}, '/file/read-case "case files/a.cas.h5"\n'),
        ("/file/set-tui-version", {"Version": "25.2"}, '/file/set-tui-version "25.2"\n'),
        ("/solve/iterate", {"Iterations": 10}, "/solve/iterate 10\n"),
        ("/solve/initialize/hyb-initialization", {}, "/solve/initialize/hyb-initialization\n"),
    ]
    for path, values, expected in cases:
        row = rows[path]
        assert row["parameter_status"] == "partial"
        result = render_command(row, values)
        assert result.text == expected and result.warnings
        assert active_names(row, values) == list(values)
    assert not render_command(rows["/file/read-case"]).ready
    assert not render_command(rows["/file/read-case"], {"FileName": 'bad"name'}).ready
    assert not render_command(rows["/solve/iterate"], {"Iterations": 0}).ready
    assert not render_command(rows["/solve/iterate"], {"Iterations": True}).ready
    assert not render_command(rows["/file/set-tui-version"], {"Version": "26.1"}).ready
    row = rows["/solve/iterate"]
    row["field_evidence"] = [e for e in row["field_evidence"] if e["field"] != "extensions.tui_inline_form"]
    assert not render_command(row, {"Iterations": 10}).ready


def test_startup_example_preserves_shared_mode_and_order():
    pack = load_pack("fluent", "25.2")
    flows, _ = project_workflows(pack["commands"], pack["workflow_packs"])
    flow = next(f for f in flows if f["id"] == "fluent-25r2-startup-example")
    rows = [stage["commands"][0] for stage in flow["stages"]]
    assert [r["command_path"] for r in rows] == [
        "/file/read-case", "/solve/initialize/initialize-flow", "/solve/iterate",
    ]
    assert rows[0]["mode_scope"] == "unknown"
    assert flow["stages"][0]["shared_commands"] == [rows[0]["command_id"]]


def test_meshing_migration_values_remain_partial():
    rows = {r["command_path"]: r for r in load_pack("fluent", "25.2")["commands"]}
    for path in ("/mesh/rapid-octree/geometry/volume-specification",
                 "/mesh/rapid-octree/boundary-treatment",
                 "/mesh/rapid-octree/boundary-mesh-optimization"):
        row = rows[path]
        assert row["mode_scope"] == "meshing" and row["parameter_status"] == "partial"
        assert row["extensions"]["documented_values"]
        assert not render_command(row).ready
