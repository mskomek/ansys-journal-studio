import pytest

from ansys_journal_studio.core.commands.packs import load_pack
from ansys_journal_studio.gui.browser_views import reference_workflows
from ansys_journal_studio.gui.i18n import catalog


@pytest.mark.parametrize(("product", "first", "last"), [
    ("mechanical", "analysis", "report"),
    ("workbench", "geometry", "results"),
    ("spaceclaim", "pull", "modify"),
    ("designmodeler", "planes", "extrude"),
])
def test_mechanical_product_guides(product, first, last):
    pack = load_pack(product, "25.2")
    if product == "workbench":
        assert pack["inventory_status"] == "PARTIAL"
        assert {row["command_path"] for row in pack["commands"]} == {
            "GetTemplate", "GetSystem", "Open", "Save",
            "system1.GetContainer", "setup1.Edit", "setup1.Exit", "setup1.SendCommand",
            "template1.CreateSystem",
        }
    elif product == "mechanical":
        assert pack["inventory_status"] == "PARTIAL"
        assert len(pack["commands"]) == 12
    elif product == "spaceclaim":
        assert pack["inventory_status"] == "PARTIAL"
        assert not pack["commands"]
        evidence = pack["inventory_evidence"]
        assert evidence["native_command_denominator"] is None
        assert evidence["verified_native_signatures"] == 0
        assert all(source["release"] == "25.2" for source in evidence["sources"])
    else:
        assert pack["inventory_status"] == "NOT_RESEARCHED"
        assert not pack["commands"]
    flow = next(flow for flow in reference_workflows(pack["workflow_packs"], product, "25.2")
                if flow["stages"][0]["id"] == first)
    assert flow["stages"][0]["id"] == first
    assert flow["stages"][-1]["id"] == last
    assert all(not stage["commands"] for stage in flow["stages"])


def test_spaceclaim_recording_reference_keeps_ui_actions_separate():
    pack = load_pack("spaceclaim", "25.2")
    flow = next(flow for flow in reference_workflows(pack["workflow_packs"], "spaceclaim", "25.2")
                if flow["id"] == "spaceclaim-25r2-script-recording")
    assert [stage["id"] for stage in flow["stages"]] == ["create", "record", "save"]
    assert all(not stage["commands"] for stage in flow["stages"])
    for language in ("en", "tr"):
        labels = catalog(language)
        assert flow["label_key"] in labels
        assert all(stage["label_key"] in labels for stage in flow["stages"])
