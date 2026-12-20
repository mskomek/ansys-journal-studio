from ansys_journal_studio.core.commands.packs import load_pack
from ansys_journal_studio.core.commands.render import render_command


def test_mshape_context_defaults_and_dimensions():
    rows = {r["command_path"]: r for r in load_pack("mechanical-apdl", "25.2")["commands"]}
    row = rows["MSHAPE"]
    assert render_command(row).text == "MSHAPE\n"
    assert render_command(row, {"KEY": 1, "Dimension": "3D"}).text == "MSHAPE,1,3D\n"
    assert render_command(row, {"Dimension": "2D"}).text == "MSHAPE,,2D\n"
    assert not render_command(row, {"Dimension": "4D"}).ready
    assert not render_command(row, {"KEY": 2}).ready


def test_load_and_size_defaults_remain_partial():
    rows = {r["command_path"]: r for r in load_pack("mechanical-apdl", "25.2")["commands"]}
    for name, field, value in [("BF", "MESHFLAG", 0), ("BFE", "STLOC", 1),
                               ("LESIZE", "SPACE", 1.0), ("LESIZE", "LAYER1", 0.0)]:
        row = rows[name]
        param = next(p for p in row["parameters"] if p["name"] == field)
        assert param["default"] == {"kind": "literal", "value": value}
        assert row["parameter_status"] == "partial"
        assert not render_command(row).ready
    assert rows["ESIZE"]["parameter_status"] == "partial"
    assert not render_command(rows["ESIZE"]).ready
