import pytest

from ansys_journal_studio.core.commands.packs import load_pack
from ansys_journal_studio.gui.browser_views import reference_workflows


@pytest.mark.parametrize(("product", "flow_count"), [
    ("aqwa", 2), ("motion", 1),
])
def test_product_guides_do_not_claim_executable_mappings(product, flow_count):
    pack = load_pack(product, "25.2")
    if product == "aqwa":
        assert pack["inventory_status"] == "PARTIAL"
        assert {row["command_path"] for row in pack["commands"]} == {"DPTH", "DENS", "ACCG"}
    else:
        assert pack["inventory_status"] == "NOT_RESEARCHED"
        assert pack["commands"] == []
    flows = reference_workflows(pack["workflow_packs"], product, "25.2")
    assert len(flows) == flow_count
    assert all(not stage["commands"] for flow in flows for stage in flow["stages"])


def test_aqwa_external_mesh_precedes_link_and_configuration():
    pack = load_pack("aqwa", "25.2")
    flow = next(f for f in pack["workflow_packs"] if f["id"].endswith("external"))
    ids = [stage["id"] for stage in flow["stages"]]
    assert ids.index("mesh_external") < ids.index("link") < ids.index("configure")
