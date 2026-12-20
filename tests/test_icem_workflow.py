"""Check the documented ICEM replay example ordering."""

from ansys_journal_studio.core.commands.packs import load_pack
from ansys_journal_studio.core.commands.render import render_command
from ansys_journal_studio.core.commands.workflows import project_workflows


def test_recorded_icem_replay_order():
    pack = load_pack("icem", "25.2")
    flows, _unknown = project_workflows(pack["commands"], pack["workflow_packs"])
    flow = next(item for item in flows if item["id"] == "icem-25r2-parametric-replay")
    assert flow["ordering"] == "documented_example"
    commands = [row for stage in flow["stages"] for row in stage["commands"]]
    assert [row["command_path"] for row in commands] == [
        "ic_load_tetin", "ic_hex_surface_blocking", "ic_geo_new_family", "ic_hex_twod_to_threed",
        "ic_hex_set_mesh", "ic_hex_create_mesh", "ic_hex_write_file", "ic_uns_load",
    ]
    for row in commands:
        if row["parameter_status"] != "complete":
            assert not render_command(row).ready
