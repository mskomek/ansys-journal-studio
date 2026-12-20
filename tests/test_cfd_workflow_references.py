import pytest

from ansys_journal_studio.core.commands.packs import load_pack
from ansys_journal_studio.gui.browser_views import reference_workflows


@pytest.mark.parametrize(("product", "first", "last"), [
    ("cfx", "workdir", "results"),
    ("cfd-post", "start", "tables"),
    ("icem", "workdir", "export"),
    ("turbo-grid", "geometry", "save"),
])
def test_cfd_guide_references_remain_unmapped(product, first, last):
    pack = load_pack(product, "25.2")
    if product == "cfx":
        assert pack["inventory_status"] == "PARTIAL"
        assert {row["command_path"] for row in pack["commands"]} == {">load", ">delete", ">gtmImport"}
    elif product == "cfd-post":
        assert pack["inventory_status"] == "PARTIAL"
        complete = [row for row in pack["commands"] if row["parameter_status"] == "complete"]
        assert {row["command_path"] for row in complete} == {
            ">load", ">readsession", ">savestate", ">readstate", ">print", ">chart"
        }
    elif product == "icem":
        assert pack["inventory_status"] == "PARTIAL"
        assert {row["command_path"] for row in pack["commands"] if row["parameter_status"] == "complete"} == {
            "ic_geo_new_family", "ic_geo_cre_pnt", "ic_load_tetin", "ic_save_tetin",
            "ic_uns_load", "ic_save_unstruct"
        }
    elif product == "turbo-grid":
        assert pack["inventory_status"] == "PARTIAL"
        assert {row["command_path"] for row in pack["commands"]} == {
            ">mesh", ">saveblade", ">tetin", ">savemesh", ">readsession", ">savestate",
            ">print", ">chart", ">delete", ">session stop", ">calculate", ">readstate", ">session start"
        }
    else:
        assert pack["inventory_status"] == "NOT_RESEARCHED"
        assert pack["commands"] == []
    flow, = reference_workflows(pack["workflow_packs"], product, "25.2")
    assert flow["stages"][0]["id"] == first
    assert flow["stages"][-1]["id"] == last
    assert all(not stage["commands"] for stage in flow["stages"])
