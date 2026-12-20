"""Verify Mechanical script examples and restricted indexed receivers."""

from copy import deepcopy

from ansys_journal_studio.core.commands.packs import load_pack
from ansys_journal_studio.core.commands.render import render_command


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
