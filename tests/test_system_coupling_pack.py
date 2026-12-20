from ansys_journal_studio.core.commands.packs import load_pack
from ansys_journal_studio.core.commands.render import render_command
from ansys_journal_studio.gui.browser_views import reference_workflows


def test_system_coupling_partial_parameters_and_guide_order():
    pack = load_pack("system-coupling", "25.2")
    rows = {row["command_path"]: row for row in pack["commands"]}
    transfer = rows["AddDataTransfer"]
    assert transfer["parameter_status"] == "partial"
    assert transfer["parameters"][1]["choices"] == ["One", "Two"]
    assert not render_command(transfer).ready
    assert not render_command(rows["AddAerodampingDataTransfers"]).ready
    flows = reference_workflows(pack["workflow_packs"], "system-coupling", "25.2")
    flows = [flow for flow in flows if flow.get("reference_only")]
    assert len(flows) == 2
    mapping = next(flow for flow in flows if flow["id"].endswith("mapping"))
    stages = [stage["id"] for stage in mapping["stages"]]
    assert stages.index("participants") < stages.index("interfaces") < stages.index("map")
    assert stages.index("map") < stages.index("write")
    assert all(not stage["commands"] for flow in flows for stage in flow["stages"])
