"""Check source-backed load-step references and conservative rendering."""

from ansys_journal_studio.core.commands.packs import load_pack
from ansys_journal_studio.core.commands.render import render_command


def test_load_step_reference_fields():
    rows = {row["command_path"]: row for row in load_pack("mechanical-apdl", "25.2")["commands"]}
    partial = {"ACEL": ["ACEL_X", "ACEL_Y", "ACEL_Z"]}
    for name, fields in partial.items():
        row = rows[name]
        assert row["extensions"]["signature_fields"] == fields
        assert row["sources"][0]["url"].endswith(f"/v252/en/ans_cmd/Hlp_C_{name}.html")
        assert row["parameter_status"] == "partial"

    expected = {
        "KBC": ["KEY", "OMGSQRDKEY"],
        "DELTIM": ["DTIME", "DTMIN", "DTMAX", "Carry", "ForceKey"],
        "NSUBST": ["NSBSTP", "NSBMX", "NSBMN", "Carry"],
        "TIME": ["TIME"],
    }
    for name, fields in expected.items():
        row = rows[name]
        assert [item["name"] for item in row["parameters"]] == fields
        assert row["sources"][0]["url"].endswith(f"/v252/en/ans_cmd/Hlp_C_{name}.html")
        assert row["parameter_status"] == "complete"

    assert render_command(rows["KBC"]).text == "KBC,0,0\n"


def test_large_deflection_key():
    rows = {row["command_path"]: row for row in load_pack("mechanical-apdl", "25.2")["commands"]}
    assert render_command(rows["NLGEOM"]).text == "NLGEOM,OFF\n"
    assert render_command(rows["NLGEOM"], {"Key": "ON"}).text == "NLGEOM,ON\n"
    assert not render_command(rows["NLGEOM"], {"Key": "INVALID"}).ready


def test_complex_reference_signatures_remain_unrenderable():
    rows = {row["command_path"]: row for row in load_pack("mechanical-apdl", "25.2")["commands"]}
    for name in ("NROPT", "EQSLV", "CP", "CE", "OUTRES", "MODOPT", "MXPAND", "SF", "SFE", "BF", "BFE"):
        row = rows[name]
        assert row["sources"][0]["url"].endswith(f"/v252/en/ans_cmd/Hlp_C_{name}.html")
        assert row["extensions"]["signature_fields"]
        assert not render_command(row).ready
    assert rows["MODOPT"]["parameters"][0]["default"] == {"kind": "required"}
    assert rows["SFE"]["parameters"][0]["default"] == {"kind": "literal", "value": 1}
