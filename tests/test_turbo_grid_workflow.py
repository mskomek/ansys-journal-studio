"""Check the documented TurboGrid batch example ordering."""

from ansys_journal_studio.core.commands.packs import load_pack
from ansys_journal_studio.core.commands.workflows import project_workflows


def test_turbo_grid_mesh_example_order():
    pack = load_pack("turbo-grid", "25.2")
    flows, _unknown = project_workflows(pack["commands"], pack["workflow_packs"])
    flow = next(item for item in flows if item["id"] == "turbo-grid-25r2-mesh-example")
    assert flow["ordering"] == "documented_example"
    assert [row["command_path"] for stage in flow["stages"] for row in stage["commands"]] == [
        ">mesh", ">savemesh"
    ]
    assert flow["stages"][1]["commands"][0]["parameter_status"] == "partial"
