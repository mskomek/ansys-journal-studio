from ansys_journal_studio.core.commands.packs import load_pack
from ansys_journal_studio.core.commands.workflows import project_workflows
from ansys_journal_studio.gui.browser_views import browser_entries


def test_mapdl_selected_commands_follow_basic_analysis_guide():
    pack = load_pack("mechanical-apdl", "25.2")
    flows, _ = project_workflows(pack["commands"], pack["workflow_packs"])
    stages = flows[0]["stages"]
    assert [stage["id"] for stage in stages] == ["build", "solve", "results"]
    assert [[row["command_path"] for row in stage["commands"]] for stage in stages] == [
        ["/PREP7"], ["SOLVE"], ["/POST1"],
    ]
    entries = browser_entries(pack["commands"], "workflow", pack["workflow_packs"])
    mapped = [row["command_path"] for groups, row in entries
              if groups[0][0][2] == "mapdl-25r2-basic-analysis"]
    assert mapped == ["/PREP7", "SOLVE", "/POST1"]
    assert len(entries) == len(pack["commands"])
