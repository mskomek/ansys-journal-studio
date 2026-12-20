"""Check the documented CFD-Post file action grouping."""

from ansys_journal_studio.core.commands.packs import load_pack
from ansys_journal_studio.core.commands.workflows import project_workflows
from ansys_journal_studio.gui.i18n import catalog


def test_file_actions_are_alternatives_in_one_stage():
    pack = load_pack("cfd-post", "25.2")
    flows, _ = project_workflows(pack["commands"], pack["workflow_packs"])
    flow = next(item for item in flows if item["id"] == "cfd-post-25r2-file-actions")
    assert len(flow["stages"]) == 1
    assert {row["command_path"] for row in flow["stages"][0]["commands"]} == {
        ">load", ">readsession"
    }
    for language in ("en", "tr"):
        labels = catalog(language)
        assert flow["label_key"] in labels
        assert flow["stages"][0]["label_key"] in labels
