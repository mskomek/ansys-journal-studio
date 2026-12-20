"""Verify Mechanical script examples and restricted indexed receivers."""

from copy import deepcopy

from ansys_journal_studio.core.commands.packs import load_pack
from ansys_journal_studio.core.commands.render import render_command
from ansys_journal_studio.core.commands.workflows import project_workflows
from ansys_journal_studio.gui.i18n import catalog


def test_static_structural_script_calls():
    rows = {row["command_path"]: row for row in load_pack("mechanical", "25.2")["commands"]}
    path = "Model.Analyses[0].Solution.AddTotalDeformation"
    assert render_command(rows[path]).text == path + "()\n"
    assert render_command(rows["Model.Mesh.GenerateMesh"]).text == "Model.Mesh.GenerateMesh()\n"
    solve = rows["Model.Analyses[0].Solution.Solve"]
    assert not render_command(solve).ready
    assert solve["extensions"]["documented_example_call"].endswith("Solve(True)")
    for invalid in ("Model.Analyses[-1].Solve", "Model.Analyses[0;bad].Solve", "Model..Solve"):
        row = deepcopy(rows[path])
        row["command_path"] = invalid
        assert not render_command(row).ready


def test_static_script_workflow_follows_example_sections():
    pack = load_pack("mechanical", "25.2")
    flows, _ = project_workflows(pack["commands"], pack["workflow_packs"])
    flow = next(f for f in flows if f["id"] == "mechanical-25r2-static-script")
    assert [s["id"] for s in flow["stages"]] == ["mesh", "supports", "results", "solve"]
    assert [len(s["commands"]) for s in flow["stages"]] == [1, 1, 3, 1]
    for language in ("en", "tr"):
        assert flow["label_key"] in catalog(language)
        assert all(stage["label_key"] in catalog(language) for stage in flow["stages"])


def test_formal_mechanical_analysis_methods():
    rows = {row["command_path"]: row for row in load_pack("mechanical", "25.2")["commands"]}
    for path in ("Model.AddStaticStructuralAnalysis", "Model.AddNamedSelection",
                 "Model.Analyses[0].AddForce", "Model.Analyses[0].Solution.AddEquivalentStress"):
        assert render_command(rows[path]).text == path + "()\n"
        assert "/act_ref/" in rows[path]["sources"][0]["url"]
    solve = rows["Model.Analyses[0].Solve"]
    assert not render_command(solve).ready
    assert render_command(solve, {"wait": True}).text == "Model.Analyses[0].Solve(True)\n"
    assert render_command(solve, {"wait": False}).text == "Model.Analyses[0].Solve(False)\n"
    assert not render_command(solve, {"wait": "True"}).ready
    evaluate = "Model.Analyses[0].Solution.EvaluateAllResults"
    assert render_command(rows[evaluate]).text == evaluate + "()\n"


def test_post_processing_example_order():
    pack = load_pack("mechanical", "25.2")
    flows, _ = project_workflows(pack["commands"], pack["workflow_packs"])
    flow = next(item for item in flows if item["id"] == "mechanical-25r2-post-results")
    assert [stage["id"] for stage in flow["stages"]] == ["results", "evaluate"]
    assert [row["command_path"].split(".")[-1] for stage in flow["stages"]
            for row in stage["commands"]] == ["AddTotalDeformation", "AddEquivalentStress", "EvaluateAllResults"]
    for language in ("en", "tr"):
        labels = catalog(language)
        assert flow["label_key"] in labels
        assert all(stage["label_key"] in labels for stage in flow["stages"])
