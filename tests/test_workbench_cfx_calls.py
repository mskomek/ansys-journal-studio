"""Check receiver-specific Workbench calls used by the CFX journal example."""

from ansys_journal_studio.core.commands.packs import load_pack
from ansys_journal_studio.core.commands.render import render_command


def test_cfx_container_calls():
    rows = {row["command_path"]: row for row in load_pack("workbench", "25.2")["commands"]}
    assert render_command(rows["system1.GetContainer"], {"ComponentName": "Setup"}).text == (
        "system1.GetContainer(ComponentName='Setup')\n"
    )
    assert not render_command(rows["system1.GetContainer"]).ready
    assert render_command(rows["setup1.Edit"]).text == "setup1.Edit()\n"
    assert rows["setup1.Edit"]["parameters"][0]["default"] == {"kind": "literal", "value": True}
    assert render_command(rows["setup1.Edit"], {"Interactive": False}).text == (
        "setup1.Edit(Interactive=False)\n"
    )
    assert render_command(rows["setup1.Exit"]).text == "setup1.Exit()\n"
    assert render_command(rows["setup1.SendCommand"], {"Command": ">load"}).text == (
        "setup1.SendCommand(Command='>load')\n"
    )
    assert not render_command(rows["setup1.SendCommand"]).ready
    create = rows["template1.CreateSystem"]
    assert create["parameter_status"] == "partial"
    assert create["extensions"]["signature_fields"] == [
        "ComponentsToShare", "DataTransferFrom", "DataTransferTo", "Name", "Position", "RelativeTo"
    ]
    assert not render_command(create).ready
