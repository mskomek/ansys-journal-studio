"""Check documented MAPDL controls and their conservative rendering."""

from ansys_journal_studio.core.commands.packs import load_pack
from ansys_journal_studio.core.commands.render import render_command


def test_coordinate_and_mesh_controls():
    rows = {row["command_path"]: row for row in load_pack("mechanical-apdl", "25.2")["commands"]}
    assert render_command(rows["CSYS"]).text == "CSYS,0\n"
    assert render_command(rows["CSYS"], {"KCN": 15}).text == "CSYS,15\n"
    assert not render_command(rows["CSYS"], {"KCN": 3}).ready
    assert not render_command(rows["CSYS"], {"KCN": 8}).ready
    assert render_command(rows["MSHKEY"]).text == "MSHKEY,0\n"
    assert render_command(rows["MSHKEY"], {"KEY": 2}).text == "MSHKEY,2\n"
    assert not render_command(rows["MSHKEY"], {"KEY": 3}).ready
    assert not render_command(rows["WPCSYS"]).ready
    assert rows["LSEL"]["parameters"][1]["default"] == {"kind": "literal", "value": "LINE"}
