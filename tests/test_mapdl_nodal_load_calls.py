"""Check numeric structural nodal loads and reserved positions."""

from ansys_journal_studio.core.commands.packs import load_pack
from ansys_journal_studio.core.commands.render import render_command


def test_structural_constraints_and_forces():
    rows = {row["command_path"]: row for row in load_pack("mechanical-apdl", "25.2")["commands"]}
    assert render_command(rows["D"], {"Node": 1, "Lab": "UX", "VALUE": 0}).text == "D,1,UX,0\n"
    assert render_command(rows["D"], {
        "Node": 1, "Lab": "UX", "VALUE": 0, "Lab2": "UY", "Lab3": "UZ"
    }).text == "D,1,UX,0,,,,UY,UZ\n"
    assert render_command(rows["F"], {"Node": 2, "Lab": "FX", "VALUE": 5, "MESHFLAG": 0}).text == (
        "F,2,FX,5,,,,,,0\n"
    )
    assert not render_command(rows["F"], {"Node": 2, "Lab": "FX", "VALUE": 5, "MESHFLAG": 1}).ready
    assert not render_command(rows["D"], {"Node": 1, "Lab": "UX", "VALUE": 0, "Lab3": "UZ"}).ready
