from ansys_journal_studio.core.commands.packs import load_pack
from ansys_journal_studio.core.commands.workflows import project_workflows
from ansys_journal_studio.gui.browser_views import browser_entries, workflow_group_labels


def test_mapdl_selected_commands_follow_basic_analysis_guide():
    pack = load_pack("mechanical-apdl", "25.2")
    flows, _ = project_workflows(pack["commands"], pack["workflow_packs"])
    stages = flows[0]["stages"]
    assert [stage["id"] for stage in stages] == [
        "build", "enter", "solve", "exit", "results", "history",
    ]
    assert [[row["command_path"] for row in stage["commands"]] for stage in stages] == [
        ["/PREP7"], ["FINISH", "/SOLU"], ["SOLVE"], ["FINISH"], ["/POST1"], ["/POST26"],
    ]
    entries = browser_entries(pack["commands"], "workflow", pack["workflow_packs"])
    mapped = [row["command_path"] for groups, row in entries
              if groups[0][0][2] == "mapdl-25r2-basic-analysis"]
    assert mapped == ["/PREP7", "FINISH", "/SOLU", "SOLVE", "FINISH", "/POST1", "/POST26"]
    assert len(entries) == len(pack["commands"]) + 1
    labels = workflow_group_labels(pack["workflow_packs"])
    assert labels[("group", "workflow", "mapdl-25r2-basic-analysis", "build")] == "workflow.mapdl.build"


def test_native_workflow_groups_use_selected_language(wx_session):
    import pytest

    pytest.importorskip("wx")
    from ansys_journal_studio.gui import i18n
    from ansys_journal_studio.gui.frame import AnsysFrame

    previous = i18n.language()
    i18n.set_language("tr")
    frame = AnsysFrame()
    try:
        pack = load_pack("mechanical-apdl", "25.2")
        pane = frame.command_pane
        pane.set_context("mechanical-apdl", "25.2")
        pane.set_view("workflow")
        pane.set_commands(pack["commands"], pack["workflow_packs"])
        key = ("group", "workflow", "mapdl-25r2-basic-analysis", "build")
        assert pane.tree.GetItemText(pane._nodes[key]) == i18n.text("workflow.mapdl.build")
    finally:
        frame.Close()
        wx_session.Yield()
        i18n.set_language(previous)
