"""Check receiver-specific Workbench calls used by the CFX journal example."""

from ansys_journal_studio.core.commands.packs import load_pack
from ansys_journal_studio.core.commands.render import render_command
from ansys_journal_studio.core.commands.workflows import ordered_stages
from ansys_journal_studio.gui.i18n import catalog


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
    assert create["parameter_status"] == "complete"
    assert create["extensions"]["signature_fields"] == [
        "ComponentsToShare", "DataTransferFrom", "DataTransferTo", "Name", "Position", "RelativeTo"
    ]
    assert render_command(create).text == "template1.CreateSystem()\n"
    result = render_command(create, {
        "ComponentsToShare": ["component1", "component2"], "Position": "Left", "RelativeTo": "system1"
    })
    assert result.text == ("template1.CreateSystem(ComponentsToShare=[component1, component2], "
                           "Position='Left', RelativeTo=system1)\n")
    assert not render_command(create, {"RelativeTo": "system1.delete()"}).ready
    assert not render_command(create, {"DataTransferFrom": ["x;bad()"]}).ready
    assert not render_command(create, {"Position": "Unknown"}).ready


def test_cfx_journal_workflow_order():
    pack = load_pack("workbench", "25.2")
    flow = next(item for item in pack["workflow_packs"] if item["id"] == "workbench-25r2-cfx-journal")
    stages = ordered_stages(flow)
    assert [stage["id"] for stage in stages] == [
        "system", "setup", "mesh", "inlet", "outlet", "exit", "save"
    ]
    assert stages[2]["commands"] == stages[3]["commands"] == stages[4]["commands"]
    for language in ("en", "tr"):
        labels = catalog(language)
        assert flow["label_key"] in labels
        assert all(stage["label_key"] in labels for stage in stages)
