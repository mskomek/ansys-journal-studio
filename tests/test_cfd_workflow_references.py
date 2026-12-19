import pytest

from ansys_journal_studio.core.commands.packs import load_pack
from ansys_journal_studio.gui.browser_views import reference_workflows


@pytest.mark.parametrize(("product", "first", "last"), [
    ("cfx", "workdir", "results"),
    ("cfd-post", "start", "tables"),
    ("icem", "workdir", "export"),
    ("turbo-grid", "geometry", "save"),
])
def test_cfd_guides_do_not_claim_command_inventory(product, first, last):
    pack = load_pack(product, "25.2")
    assert pack["inventory_status"] == "NOT_RESEARCHED"
    assert pack["commands"] == []
    flow, = reference_workflows(pack["workflow_packs"], product, "25.2")
    assert flow["stages"][0]["id"] == first
    assert flow["stages"][-1]["id"] == last
    assert all(not stage["commands"] for stage in flow["stages"])
