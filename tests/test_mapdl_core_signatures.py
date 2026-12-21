"""Source-backed MAPDL 25.2 core signatures promoted in round 8."""

import re

from ansys_journal_studio.core.commands.packs import load_pack
from ansys_journal_studio.core.commands.prompts import has_evidence
from ansys_journal_studio.core.commands.render import render_command


FIELDS = {
    "/CLEAR": ["Read"],
    "/TITLE": ["Title"],
    "/UNITS": ["Label", "LENFACT", "MASSFACT", "TIMEFACT", "TEMPFACT",
                "TOFFST", "CHARGEFACT", "FORCEFACT", "HEATFACT"],
    "AUTOTS": ["Key"],
    "KBC": ["KEY", "OMGSQRDKEY"],
    "TIME": ["TIME"],
    "DELTIM": ["DTIME", "DTMIN", "DTMAX", "Carry", "ForceKey"],
    "NSUBST": ["NSBSTP", "NSBMX", "NSBMN", "Carry"],
    "EPLOT": [],
    "NPLOT": ["KNUM"],
    "SAVE": ["Fname", "Ext", "Unused", "Slab"],
    "RESUME": ["Fname", "Ext", "Unused", "NOPAR", "KNOPLOT"],
    "AMESH": ["NA1", "NA2", "NINC"],
    "VMESH": ["NV1", "NV2", "NINC"],
    "LMESH": ["NL1", "NL2", "NINC"],
    "NUMCMP": ["Label"],
}


def test_round8_signatures_have_direct_http_and_field_evidence():
    rows = {row["command_path"]: row for row in load_pack("mechanical-apdl", "25.2")["commands"]}
    assert len(FIELDS) == 16

    for path, names in FIELDS.items():
        row = rows[path]
        assert row["parameter_status"] == "complete"
        assert [item["name"] for item in row["parameters"]] == names
        assert [item["parameter"] for item in row["prompts"]] == names
        assert row["sources"]
        for source in row["sources"]:
            assert source["http_status"] == 200
            assert source["final_url"] == source["url"]
            assert not source["login_marker"]
            assert re.fullmatch(r"[0-9a-f]{64}", source["body_sha256"])
        for parameter in row["parameters"]:
            name = parameter["name"]
            assert has_evidence(row, f"parameters.{name}.type")
            if "choices" in parameter:
                assert has_evidence(row, f"parameters.{name}.choices")
            if "constraints" in parameter:
                assert has_evidence(row, f"parameters.{name}.constraints")
            kind = parameter["default"]["kind"]
            if kind in ("literal", "context"):
                assert has_evidence(row, f"parameters.{name}.default")
            if kind == "none":
                assert has_evidence(row, f"parameters.{name}.omission")


def test_round8_documented_defaults_render_stably():
    rows = {row["command_path"]: row for row in load_pack("mechanical-apdl", "25.2")["commands"]}
    expected = {
        "/CLEAR": "/CLEAR,START\n",
        "/UNITS": "/UNITS,USER,1,1,1,1,0,1,1,1\n",
        "AUTOTS": "AUTOTS,ON\n",
        "KBC": "KBC,0,0\n",
        "EPLOT": "EPLOT\n",
    }
    for path, text in expected.items():
        result = render_command(rows[path])
        assert result.ready
        assert result.text == text


def test_round8_signatures_preserve_positional_fields_and_renderer_limits():
    rows = {row["command_path"]: row for row in load_pack("mechanical-apdl", "25.2")["commands"]}
    cases = {
        "/TITLE": ({"Title": "Load case"}, True, "/TITLE,Load case\n"),
        "NPLOT": ({"KNUM": 1}, True, "NPLOT,1\n"),
        "AMESH": ({"NA1": "AreaA", "NA2": 8}, True, "AMESH,AreaA,8,1\n"),
        "VMESH": ({"NV1": "VolumeA", "NV2": 2}, True, "VMESH,VolumeA,2,1\n"),
        "LMESH": ({"NL1": "LineA", "NL2": 4}, True, "LMESH,LineA,4,1\n"),
        "NUMCMP": ({"Label": "NODE"}, True, "NUMCMP,NODE\n"),
        "TIME": ({"TIME": 2.5}, True, "TIME,2.5\n"),
        "DELTIM": ({"DTIME": 1, "DTMIN": 0.1, "DTMAX": 2,
                    "Carry": "ON", "ForceKey": "FORCE"}, True,
                   "DELTIM,1,0.1,2,ON,FORCE\n"),
        "NSUBST": ({"NSBSTP": 10, "NSBMX": 20, "NSBMN": 2, "Carry": "OFF"}, True,
                   "NSUBST,10,20,2,OFF\n"),
        "SAVE": ({"Fname": "case", "Ext": "db", "Slab": "MODEL"}, False,
                 "unsupported APDL field type: string"),
        "RESUME": ({"Fname": "case", "Ext": "db", "NOPAR": 1, "KNOPLOT": 1}, False,
                   "unsupported APDL field type: string"),
    }
    for path, (supplied, ready, expected) in cases.items():
        result = render_command(rows[path], supplied)
        assert result.ready is ready
        if ready:
            assert result.text == expected
        else:
            assert expected in result.errors
    assert not render_command(rows["/TITLE"], {"Title": "x" * 73}).ready
