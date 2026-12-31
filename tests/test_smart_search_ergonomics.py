"""Focused tests for smart, description-aware, separator- & camelCase-tolerant command search."""

import pytest

from ansys_journal_studio.core.commands.packs import load_catalog
from ansys_journal_studio.gui.browser_views import matches_search, search_text


@pytest.fixture(scope="module")
def indexed_catalog():
    commands, _workflows = load_catalog()
    return [(cmd, search_text(cmd)) for cmd in commands]


def _matching_paths(indexed_catalog, query: str, *, product: str | None = None) -> set[str]:
    return {
        str(cmd.get("command_path", ""))
        for cmd, idx in indexed_catalog
        if (product is None or cmd.get("product_id") == product) and matches_search(query, idx)
    }


def test_separator_tolerant_write_mesh_and_broad_mesh(indexed_catalog):
    write_mesh_hits = _matching_paths(indexed_catalog, "write_mesh", product="fluent")
    assert "/file/write-mesh" in write_mesh_hits

    mesh_hits = _matching_paths(indexed_catalog, "mesh", product="fluent")
    assert "/mesh/auto-mesh" in mesh_hits
    assert "/file/write-mesh" in mesh_hits


def test_description_based_engineering_searches(indexed_catalog):
    sst_hits = _matching_paths(indexed_catalog, "sst turbulence", product="fluent")
    assert "/define/models/viscous/kw-sst?" in sst_hits

    save_case_hits = _matching_paths(indexed_catalog, "save case", product="fluent")
    assert "/file/write-case" in save_case_hits
    assert "/file/write-case-data" in save_case_hits

    transcript_hits = _matching_paths(indexed_catalog, "transcript", product="fluent")
    assert "/file/start-transcript" in transcript_hits

    element_type_hits = _matching_paths(indexed_catalog, "element type", product="mechanical-apdl")
    assert "ET" in element_type_hits

    bc_hits = _matching_paths(indexed_catalog, "boundary condition", product="fluent")
    assert "/define/boundary-conditions/zone-type" in bc_hits

    hyb_hits = _matching_paths(indexed_catalog, "hybrid initialization", product="fluent")
    assert "/solve/initialize/hyb-initialization" in hyb_hits

    conv_hits = _matching_paths(indexed_catalog, "convergence iterate", product="fluent")
    assert "/solve/iterate" in conv_hits


def test_camelcase_and_underscore_parameter_searches(indexed_catalog):
    wb_hits = _matching_paths(indexed_catalog, "get_system", product="workbench")
    assert "GetSystem" in wb_hits

    camel_query_hits = _matching_paths(indexed_catalog, "WriteMesh", product="fluent")
    assert "/file/write-mesh" in camel_query_hits

    file_name_cmds = [
        cmd
        for cmd, idx in indexed_catalog
        if matches_search("file_name", idx)
        and any(
            isinstance(param, dict) and param.get("name") == "FileName"
            for param in cmd.get("parameters") or ()
        )
    ]
    assert len(file_name_cmds) >= 1
    assert any(cmd.get("command_path") == "/file/write-mesh" for cmd in file_name_cmds)


def test_matches_search_edge_cases():
    idx = search_text({
        "command_id": "fluent.test.write_mesh",
        "product_id": "fluent",
        "version_id": "25.2",
        "mode_scope": "meshing",
        "command_path": "/file/write-mesh",
        "parameters": [{"name": "FileName", "default": {"kind": "literal", "value": "mesh.msh.h5"}}],
    })
    assert matches_search("", idx) is True
    assert matches_search("   ", idx) is True
    assert matches_search("/file/write-mesh", idx) is True
    assert matches_search("write_mesh", idx) is True
    assert matches_search("file_name", idx) is True
    assert matches_search("mesh.msh.h5", idx) is True
    assert matches_search("???", idx) is False
    assert matches_search("nonexistent_token", idx) is False


def test_command_browser_pane_live_smart_filtering(wx_session):
    wx = pytest.importorskip("wx")
    from ansys_journal_studio.gui.command_pane import CommandBrowserPane

    commands, _workflows = load_catalog()
    fluent_subset = [
        cmd
        for cmd in commands
        if cmd.get("product_id") == "fluent"
        and cmd.get("command_path") in {
            "/file/write-mesh",
            "/mesh/auto-mesh",
            "/define/models/viscous/kw-sst?",
            "/file/write-case",
            "/file/write-case-data",
            "/file/start-transcript",
        }
    ]
    assert len(fluent_subset) == 6

    frame = wx.Frame(None)
    pane = CommandBrowserPane(frame, lambda *_args, **_kwargs: None)
    try:
        pane.set_commands(fluent_subset)

        pane.search.ChangeValue("write_mesh")
        pane._filter()
        visible_paths = {
            pane.tree.GetItemData(item).get("command_path")
            for key, item in pane._nodes.items()
            if key[0] == "command"
        }
        assert "/file/write-mesh" in visible_paths
        assert "/define/models/viscous/kw-sst?" not in visible_paths
        assert "/file/start-transcript" not in visible_paths

        pane.search.ChangeValue("sst turbulence")
        pane._filter()
        visible_paths = {
            pane.tree.GetItemData(item).get("command_path")
            for key, item in pane._nodes.items()
            if key[0] == "command"
        }
        assert visible_paths == {"/define/models/viscous/kw-sst?"}
    finally:
        frame.Destroy()
        wx_session.Yield()
