from ansys_journal_studio.core.commands.packs import load_pack
from ansys_journal_studio.core.commands.workflows import project_workflows
from ansys_journal_studio.gui.browser_views import browser_entries, workflow_group_labels


def test_mapdl_selected_commands_follow_basic_analysis_guide():
    pack = load_pack("mechanical-apdl", "25.2")
    flows, _ = project_workflows(pack["commands"], pack["workflow_packs"])
    basic = next(flow for flow in flows if flow["id"] == "mapdl-25r2-basic-analysis")
    stages = basic["stages"]
    assert [stage["id"] for stage in stages] == [
        "build", "enter", "solve", "exit", "results", "history",
    ]
    by_stage = {stage["id"]: {row["command_path"] for row in stage["commands"]}
                for stage in stages}
    assert by_stage["build"] == {
        "/PREP7", "/CLEAR", "/TITLE", "/UNITS", "AMESH", "VMESH", "LMESH",
        "EPLOT", "NPLOT", "NUMCMP",
    }
    assert by_stage["enter"] == {"FINISH", "/SOLU"}
    assert by_stage["solve"] == {"SOLVE", "AUTOTS", "KBC", "TIME", "DELTIM", "NSUBST"}
    assert by_stage["exit"] == {"FINISH"}
    assert by_stage["results"] == {"/POST1"}
    assert by_stage["history"] == {"/POST26"}

    command_ids = {row["command_path"]: row["command_id"] for row in pack["commands"]}
    expected_sources = {
        "/CLEAR": "mapdl-25r2-clear", "/TITLE": "mapdl-25r2-title",
        "/UNITS": "mapdl-25r2-units", "AMESH": "mapdl-25r2-amesh",
        "VMESH": "mapdl-25r2-vmesh", "LMESH": "mapdl-25r2-lmesh",
        "EPLOT": "mapdl-25r2-eplot", "NPLOT": "mapdl-25r2-nplot",
        "NUMCMP": "mapdl-25r2-numcmp", "AUTOTS": "mapdl-25r2-autots",
        "KBC": "mapdl-25r2-kbc", "TIME": "mapdl-25r2-time",
        "DELTIM": "mapdl-25r2-deltim", "NSUBST": "mapdl-25r2-nsubst",
    }
    stage_sources = {**stages[0]["command_sources"], **stages[2]["command_sources"]}
    assert stage_sources == {command_ids[path]: source for path, source in expected_sources.items()}

    entries = browser_entries(pack["commands"], "workflow", pack["workflow_packs"])
    mapped = {row["command_path"] for groups, row in entries
              if groups[0][0][2] == "mapdl-25r2-basic-analysis"}
    assert mapped == set(expected_sources) | {"/PREP7", "FINISH", "/SOLU", "SOLVE", "/POST1", "/POST26"}
    assert len(entries) == len(pack["commands"]) + 4

    database = next(flow for flow in flows if flow["id"] == "mapdl-25r2-database-operations")
    database_stage = database["stages"][0]
    assert database_stage["id"] == "database"
    assert {row["command_path"] for row in database_stage["commands"]} == {"SAVE", "RESUME"}
    assert database_stage["command_sources"] == {
        command_ids["SAVE"]: "mapdl-25r2-save",
        command_ids["RESUME"]: "mapdl-25r2-resume",
    }
    labels = workflow_group_labels(pack["workflow_packs"])
    assert labels[("group", "workflow", "mapdl-25r2-basic-analysis", "build")] == "workflow.mapdl.build"
    assert labels[("group", "workflow", "mapdl-25r2-database-operations", "database")] == "workflow.mapdl.database"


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
        database_key = ("group", "workflow", "mapdl-25r2-database-operations", "database")
        assert pane.tree.GetItemText(pane._nodes[database_key]) == i18n.text("workflow.mapdl.database")
    finally:
        frame.Close()
        wx_session.Yield()
        i18n.set_language(previous)
