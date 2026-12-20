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
    assert render_command(family, {"name": "Solid"}).text == "ic_geo_new_family Solid\n"
    result = render_command(point, {"family": "Solid", "name": "P1", "pnt": [1, 2, 3]})
    assert result.text == "ic_geo_cre_pnt Solid P1 {1 2 3}\n"
    assert result.provenance["in_lcs"] == "omitted"
    assert render_command(point, {"family": "Solid", "name": "P1", "pnt": [1, 2, 3],
                                  "in_lcs": 0}).text == "ic_geo_cre_pnt Solid P1 {1 2 3} 0\n"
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


def test_icem_geometry_file_actions():
    rows = {row["command_path"]: row for row in load_pack("icem", "25.2")["commands"]}
    load = rows["ic_load_tetin"]
    save = rows["ic_save_tetin"]
    assert render_command(load, {"filenames": ["C:/mesh/a.tin", "C:/mesh/b.tin"]}).text == (
        "ic_load_tetin {C:/mesh/a.tin C:/mesh/b.tin}\n"
    )
    assert render_command(save, {"file": "C:/mesh/out.tin"}).text == (
        "ic_save_tetin C:/mesh/out.tin\n"
    )
    assert render_command(load, {"filenames": ["C:/mesh/a.tin"], "tri_tolerance": 0.1}).text == (
        "ic_load_tetin {C:/mesh/a.tin} 0.1\n"
    )
    assert not render_command(save, {"file": "C:/mesh/out.tin", "quiet": 1}).ready
    assert not render_command(load, {"filenames": ["relative.tin"]}).ready
    assert not render_command(save, {"file": "C:/mesh/out.tin", "only_fams": "[exec bad]"}).ready


def test_icem_unstructured_mesh_files():
    rows = {row["command_path"]: row for row in load_pack("icem", "25.2")["commands"]}
    assert render_command(rows["ic_uns_load"], {"files": ["/mesh/domain.uns"]}).text == (
        "ic_uns_load {/mesh/domain.uns}\n"
    )
    save = rows["ic_save_unstruct"]
    assert render_command(save, {"file": "/mesh/out.uns", "inc_subs": 1,
                                 "resnames": "Pressure Velocity"}).text == (
        "ic_save_unstruct /mesh/out.uns 1 {Pressure Velocity}\n"
    )
    assert not render_command(rows["ic_uns_load"], {
        "files": ["/mesh/domain.uns"], "maxdim": 3, "quiet": 0,
        "reset_family_prefix": "", "check_orient": 3,
    }).ready


def test_icem_reference_inventory_preserves_unknown_signatures():
    index = json.loads((DATA_ROOT / "packs/icem/25.2/inventory.json").read_text(encoding="utf-8"))
    paths = inventory_paths(index)
    assert len(paths) == 799
    rows = {row["command_path"]: row for row in load_pack("icem", "25.2")["commands"]}
    assert paths <= rows.keys()
    assert rows["ic_geo_new_family"]["parameter_status"] == "complete"
    assert rows["ic_create_output"]["kind"] == "unknown"
    assert not render_command(rows["ic_create_output"]).ready
    reference = rows["ic_geo_get_unused_part"]
    assert "no_first_num [0]" in reference_form_labels(reference)[0]
    assert "no_first_num" in search_text(reference)
    assert not render_command(reference).ready
    index["pages"][0]["names"].append("bad name")
    with pytest.raises(ValueError, match="names"):
        inventory_paths(index)
