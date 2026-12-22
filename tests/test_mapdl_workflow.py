from ansys_journal_studio.core.commands.packs import load_pack
from ansys_journal_studio.core.commands.workflows import project_workflows
from ansys_journal_studio.gui.browser_views import browser_entries, workflow_group_labels
from ansys_journal_studio.gui.i18n import catalog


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
    memberships = {}
    for flow in pack["workflow_packs"]:
        for stage in flow["stages"]:
            for command in stage["commands"]:
                memberships[command] = memberships.get(command, 0) + 1
    assert len(entries) == len(pack["commands"]) + sum(
        max(0, count - 1) for count in memberships.values()
    )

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


def test_round10_mapdl_workflows_cover_new_signatures_with_direct_sources():
    pack = load_pack("mechanical-apdl", "25.2")
    flows, _ = project_workflows(pack["commands"], pack["workflow_packs"])
    ids = {
        "mapdl-25r2-structural-static", "mapdl-25r2-modal", "mapdl-25r2-harmonic",
        "mapdl-25r2-transient", "mapdl-25r2-selection", "mapdl-25r2-post1-review",
        "mapdl-25r2-working-plane",
    }
    by_id = {flow["id"]: flow for flow in flows if flow["id"] in ids}
    assert set(by_id) == ids
    new_paths = {
        "ANTYPE", "OUTRES", "NSEL", "ESEL", "KSEL", "LSEL", "ASEL", "VSEL",
        "MODOPT", "MXPAND", "SET", "PLNSOL", "PRNSOL", "PLESOL", "CNVTOL",
        "NROPT", "LNSRCH", "PRED", "TIMINT", "TRNOPT", "HROPT", "HARFRQ",
        "ACEL", "OMEGA", "SF", "SFA", "SFE", "DK", "DL", "DA", "FK",
        "LSCLEAR", "LSWRITE", "LSSOLVE", "WPCSYS",
    }
    covered = {row["command_path"] for flow in by_id.values()
               for stage in flow["stages"] for row in stage["commands"]}
    assert new_paths <= covered
    for flow in by_id.values():
        assert all(source["http_status"] == 200 and len(source["body_sha256"]) == 64
                   for source in flow["sources"])
        for language in ("en", "tr"):
            labels = catalog(language)
            assert flow["label_key"] in labels
            assert all(stage["label_key"] in labels for stage in flow["stages"])

    post1 = by_id["mapdl-25r2-post1-review"]
    assert [stage["id"] for stage in post1["stages"]] == ["read", "view", "listing"]
    assert post1["stages"][2]["optional"] is True
    selection = by_id["mapdl-25r2-selection"]
    assert len(selection["stages"]) == 1
    assert selection["edges"] == []
    working_plane = by_id["mapdl-25r2-working-plane"]
    assert [row["command_path"] for row in working_plane["stages"][0]["commands"]] == ["WPCSYS"]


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
        post1_key = ("group", "workflow", "mapdl-25r2-post1-review", "read")
        assert pane.tree.GetItemText(pane._nodes[post1_key]) == i18n.text("workflow.mapdl.post1.read")
    finally:
        frame.Close()
        wx_session.Yield()
        i18n.set_language(previous)
