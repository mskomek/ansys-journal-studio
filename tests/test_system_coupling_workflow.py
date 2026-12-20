from ansys_journal_studio.core.commands.packs import load_pack
from ansys_journal_studio.core.commands.workflows import project_workflows


def test_forte_fluent_example_order():
    pack = load_pack("system-coupling", "25.2")
    flows, _unknown = project_workflows(pack["commands"], pack["workflow_packs"])
    flow = next(item for item in flows if item["id"] == "system-coupling-25r2-forte-fluent-example")
    assert flow["ordering"] == "documented_example"
    assert [row["command_path"] for stage in flow["stages"] for row in stage["commands"]] == [
        "AddParticipant", "AddInterface", "AddDataTransfer", "Solve"
    ]
    assert all(stage["commands"] for stage in flow["stages"])
