"""Exercise native browser filters, views, workflows, and persistence."""

import pytest

wx = pytest.importorskip("wx")

from ansys_journal_studio.core.commands.packs import load_catalog, load_pack  # noqa: E402
from ansys_journal_studio.gui import i18n  # noqa: E402
from ansys_journal_studio.gui.command_pane import CommandBrowserPane  # noqa: E402
from ansys_journal_studio.gui.frame import AnsysFrame  # noqa: E402


@pytest.fixture
def pane(wx_session):
    frame = wx.Frame(None)
    browser = CommandBrowserPane(frame, lambda *_args, **_kwargs: None)
    yield browser
    frame.Destroy()
    wx_session.Yield()


def _visible_command_ids(browser):
    result = set()
    for page in range(browser._last_page + 1):
        result.update(key[1] for key in browser._nodes if key[0] == "command")
        if page < browser._last_page:
            browser._change_page(1)
    return result


def test_native_fluent_mode_filters_include_shared_and_exclude_opposite_mode(pane):
    rows = load_pack("fluent", "25.2")["commands"]
    pane.set_view("az")
    pane.set_commands(rows)
    pane.set_context("fluent", "25.2")

    for selection, mode in ((2, "meshing"), (3, "solution")):
        pane.mode_choice.SetSelection(selection)
        pane._mode_changed(None)
        expected = {row["command_id"] for row in rows
                    if row["mode_scope"] in (mode, "all")}
        assert pane._total == len(expected)
        assert _visible_command_ids(pane) == expected


def test_native_tree_and_az_page_through_full_shipped_catalog(pane):
    commands, workflows = load_catalog()
    assert len(commands) == 7211
    assert len(workflows) == 41

    for view in ("tree", "az"):
        pane.set_view(view)
        pane.set_commands(commands, workflows)
        assert pane._total == 7211
        assert pane._shown == pane.PAGE_SIZE
        first_page = {key[1] for key in pane._nodes if key[0] == "command"}
        assert len(first_page) == pane.PAGE_SIZE
        assert pane.next.IsEnabled()
        pane._change_page(1)
        second_page = {key[1] for key in pane._nodes if key[0] == "command"}
        assert len(second_page) == pane.PAGE_SIZE
        assert first_page.isdisjoint(second_page)


@pytest.mark.parametrize("language", ["en", "tr"])
def test_native_workflow_view_shows_mapdl_database_build_and_solve(pane, language):
    previous_language = i18n.language()
    pack = load_pack("mechanical-apdl", "25.2")
    database = next(flow for flow in pack["workflow_packs"]
                    if flow["id"] == "mapdl-25r2-database-operations")
    basic = next(flow for flow in pack["workflow_packs"]
                 if flow["id"] == "mapdl-25r2-basic-analysis")
    try:
        i18n.set_language(language)
        pane.set_language()
        pane.set_view("workflow")
        pane.set_context("mechanical-apdl", "25.2")
        pane.set_commands(pack["commands"], pack["workflow_packs"])

        for flow, stage_ids in ((database, ("database",)), (basic, ("build", "solve"))):
            flow_key = ("group", "workflow", flow["id"])
            assert pane.tree.GetItemText(pane._nodes[flow_key]) == i18n.text(flow["label_key"])
            for stage_id in stage_ids:
                stage = next(item for item in flow["stages"] if item["id"] == stage_id)
                stage_key = (*flow_key, stage_id)
                assert pane.tree.GetItemText(pane._nodes[stage_key]) == i18n.text(
                    stage["label_key"]
                )

        command_ids = {row["command_path"]: row["command_id"] for row in pack["commands"]}
        database_key = ("group", "workflow", database["id"], "database")
        for path in ("SAVE", "RESUME"):
            command_key = ("command", command_ids[path])
            assert command_key in pane._nodes
            assert pane.tree.GetItemParent(pane._nodes[command_key]) == pane._nodes[database_key]
    finally:
        i18n.set_language(previous_language)
        pane.set_language()


@pytest.mark.parametrize("view", ["tree", "az"])
def test_native_command_view_preference_persists(wx_session, tmp_path, view):
    config = wx.FileConfig(localFilename=str(tmp_path / "browser.ini"))
    frame = AnsysFrame(config=config)
    frame.command_pane.set_view(view)
    frame.Close()
    wx_session.Yield()
    config.Flush()
    assert config.Read("command_view", "") == view

    restored = AnsysFrame(config=config)
    try:
        assert restored.command_pane._view == view
    finally:
        restored.Close()
        wx_session.Yield()
