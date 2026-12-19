from ansys_journal_studio.core.commands.packs import load_pack
from ansys_journal_studio.core.commands.render import render_command
from ansys_journal_studio.core.commands.workflows import project_workflows


def test_initialization_methods_are_scoped_and_unverified_for_rendering():
    pack = load_pack("fluent", "25.2")
    workflows, _ = project_workflows(pack["commands"], pack["workflow_packs"])
    flow = next(item for item in workflows if item["id"] == "fluent-25r2-initialization-commands")
    rows = flow["stages"][0]["commands"]
    assert {row["command_path"] for row in rows} == {
        "/solve/initialize/initialize-flow", "/solve/initialize/hyb-initialization",
    }
    assert all(row["mode_scope"] == "solution" for row in rows)
    assert all(not render_command(row).ready for row in rows)
