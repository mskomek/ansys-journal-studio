"""Check explicit numeric MAPDL modeling calls against documented field order."""

from ansys_journal_studio.core.commands.packs import load_pack
from ansys_journal_studio.core.commands.render import render_command


def test_modeling_calls_and_omitted_fields():
    rows = {row["command_path"]: row for row in load_pack("mechanical-apdl", "25.2")["commands"]}
    cases = [
        ("N", {"X": 1, "Y": 2, "Z": 3, "THXY": 0, "THYZ": 0, "THZX": 0}, "N,,1,2,3,0,0,0\n"),
        ("K", {"NPT": 0, "X": 1, "Y": 2, "Z": 3}, "K,0,1,2,3\n"),
        ("L", {"P1": 1, "P2": 2}, "L,1,2\n"),
        ("L", {"P1": 1, "P2": 2, "XV1": 3}, "L,1,2,,,3\n"),
        ("E", {"I": 1, "J": 2}, "E,1,2\n"),
        ("A", {"P1": 1, "P2": 2, "P3": 3}, "A,1,2,3\n"),
    ]
    for name, values, expected in cases:
        assert render_command(rows[name], values).text == expected
        assert rows[name]["verification_status"] == "documented"
        assert rows[name]["sources"][0]["url"].endswith(f"/ans_cmd/Hlp_C_{name}.html")
    assert not render_command(rows["N"], {"X": 1, "Y": 2, "Z": 3}).ready
    assert not render_command(rows["A"], {"P1": 1, "P2": 2, "P3": 3, "P5": 5}).ready
    assert not render_command(rows["E"], {"I": 1, "K": 3}).ready


def test_numeric_material_properties():
    rows = {row["command_path"]: row for row in load_pack("mechanical-apdl", "25.2")["commands"]}
    mp = rows["MP"]
    assert render_command(mp, {"Lab": "EX", "C0": 200}).text == "MP,EX,,200\n"
    assert render_command(mp, {"Lab": "DENS", "MAT": 2, "C0": 7, "C1": 1}).text == (
        "MP,DENS,2,7,1\n"
    )
    assert not render_command(mp, {"Lab": "EX", "C0": 200, "C2": 1}).ready
    assert not render_command(mp, {"Lab": "INVALID", "C0": 200}).ready


def test_numeric_element_type_options():
    rows = {row["command_path"]: row for row in load_pack("mechanical-apdl", "25.2")["commands"]}
    et = rows["ET"]
    assert render_command(et, {"Ename": 185}).text == "ET,,185\n"
    assert render_command(et, {"ITYPE": 1, "Ename": 185, "KOP2": 1}).text == "ET,1,185,,1\n"
    assert not render_command(et, {"Ename": 0}).ready
    assert not render_command(et, {"Ename": 185, "INOPR": 2}).ready
