"""Check the reviewed geometry references without enabling incomplete rendering."""

from ansys_journal_studio.core.commands.packs import load_pack
from ansys_journal_studio.core.commands.render import render_command


def test_geometry_reference_fields_and_partial_signature():
    rows = {row["command_path"]: row for row in load_pack("mechanical-apdl", "25.2")["commands"]}
    expected = {
        "AL": [f"L{i}" for i in range(1, 11)],
        "LSTR": ["P1", "P2"],
    }
    for name, fields in expected.items():
        row = rows[name]
        assert row["extensions"]["signature_fields"] == fields
        assert row["sources"][0]["url"].endswith(f"/v252/en/ans_cmd/Hlp_C_{name}.html")
        assert row["parameter_status"] in {"unknown", "partial"}
        assert not render_command(row).ready
    assert [p["name"] for p in rows["LSTR"]["parameters"]] == ["P1", "P2"]
    assert rows["BLC4"]["parameters"][0]["default"] == {"kind": "literal", "value": 0}
    assert rows["VEXT"]["parameters"][0]["default"] == {"kind": "context"}
    assert rows["VEXT"]["parameters"][1]["default"] == {"kind": "literal", "value": 1}
    assert [parameter["name"] for parameter in rows["KSEL"]["parameters"]][-1] == "KABS"
    assert rows["KSEL"]["parameter_status"] == "complete"
