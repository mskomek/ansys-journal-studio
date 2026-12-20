"""Check documented ICEM geometry Tcl without running ICEM."""

import json

import pytest

from ansys_journal_studio.core.commands.icem import serialize_icem
from ansys_journal_studio.core.commands.icem_inventory import inventory_paths
from ansys_journal_studio.core.commands.packs import DATA_ROOT, load_pack
from ansys_journal_studio.core.commands.render import render_command
from ansys_journal_studio.gui.command_insertion import _document_dialect
from ansys_journal_studio.gui.document_dialects import product_for_dialect
from ansys_journal_studio.gui.browser_views import reference_form_labels, search_text


def test_icem_geometry_actions():
    rows = {row["command_path"]: row for row in load_pack("icem", "25.2")["commands"]}
    family = rows["ic_geo_new_family"]
    point = rows["ic_geo_cre_pnt"]
    assert render_command(family, {"name": "Solid"}).text == "ic_geo_new_family Solid 1\n"
    result = render_command(point, {"family": "Solid", "name": "P1", "pnt": [1, 2, 3]})
    assert result.text == "ic_geo_cre_pnt Solid P1 {1 2 3} 1\n"
    assert result.provenance["in_lcs"] == "documented literal"
    assert _document_dialect(point) == "icem-replay-tcl"
    assert product_for_dialect("icem-replay-tcl") == "icem"
    assert not render_command(family, {"name": "x; exec bad"}).ready
    for coordinates in ([1, 2], [1, 2, float("inf")], [1, 2, "[exec bad]"]):
        assert not render_command(point, {"family": "Solid", "name": "P1", "pnt": coordinates}).ready
    assert not render_command(point, {"family": "Solid", "name": "P1", "pnt": [1, 2, 3], "in_lcs": 2}).ready


def test_icem_serializer_rejects_unsafe_words():
    with pytest.raises(ValueError):
        serialize_icem("ic_geo_new_family;exit", [])
    with pytest.raises(ValueError):
        serialize_icem("ic_geo_new_family", [({"type": "token"}, "$x", False)])


def test_icem_reference_inventory_preserves_unknown_signatures():
    index = json.loads((DATA_ROOT / "packs/icem/25.2/inventory.json").read_text(encoding="utf-8"))
    paths = inventory_paths(index)
    assert len(paths) == 799
    rows = {row["command_path"]: row for row in load_pack("icem", "25.2")["commands"]}
    assert paths <= rows.keys()
    assert rows["ic_geo_new_family"]["parameter_status"] == "complete"
    assert rows["ic_create_output"]["kind"] == "unknown"
    assert not render_command(rows["ic_create_output"]).ready
    save = rows["ic_save_tetin"]
    assert "only_visible [0]" in reference_form_labels(save)[0]
    assert "clear_undo" in search_text(save)
    assert not render_command(save).ready
    index["pages"][0]["names"].append("bad name")
    with pytest.raises(ValueError, match="names"):
        inventory_paths(index)
