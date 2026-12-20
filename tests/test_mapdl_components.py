"""Check the documented component-selection subset."""

from ansys_journal_studio.core.commands.packs import load_pack
from ansys_journal_studio.core.commands.render import render_command


def test_cmsel_selection_and_omission():
    row = next(r for r in load_pack("mechanical-apdl", "25.2")["commands"]
               if r["command_path"] == "CMSEL")
    assert render_command(row, {"Type": "S", "Name": "WALL"}).text == "CMSEL,S,WALL\n"
    assert render_command(row, {"Type": "S", "Entity": "NODE"}).text == "CMSEL,S,,NODE\n"
    assert render_command(row, {"Type": "ALL"}).text == "CMSEL,ALL\n"
    for values in ({"Type": "ALL", "Name": "WALL"},
                   {"Name": "WALL", "Entity": "NODE"}, {"Name": "P"}):
        assert not render_command(row, values).ready
    row["field_evidence"] = [e for e in row["field_evidence"] if e["field"] != "extensions.apdl_rule"]
    assert not render_command(row, {"Name": "WALL"}).ready
