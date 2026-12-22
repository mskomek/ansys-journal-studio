import hashlib
import json
from pathlib import Path

import pytest

from ansys_journal_studio.core.commands.packs import load_pack
from ansys_journal_studio.core.commands.prompts import has_evidence
from ansys_journal_studio.core.commands.render import render_command
from ansys_journal_studio.core.commands.reviewed import apply_reviewed


ROOT = Path(__file__).resolve().parents[1]
MAPDL_PACK = ROOT / "src/ansys_journal_studio/data/packs/mechanical-apdl/25.2"


def test_round10_adds_35_directly_verified_complete_mapdl_signatures():
    expected = {
        "ANTYPE", "OUTRES", "NSEL", "ESEL", "KSEL", "LSEL", "ASEL", "VSEL",
        "MODOPT", "MXPAND", "SET", "PLNSOL", "PRNSOL", "PLESOL", "CNVTOL",
        "NROPT", "LNSRCH", "PRED", "TIMINT", "TRNOPT", "HROPT", "HARFRQ",
        "ACEL", "OMEGA", "SF", "SFA", "SFE", "DK", "DL", "DA", "FK",
        "LSCLEAR", "LSWRITE", "LSSOLVE", "WPCSYS",
    }
    commands = load_pack("mechanical-apdl", "25.2")["commands"]
    rows = {row["command_path"]: row for row in commands if row["command_path"] in expected}
    assert set(rows) == expected
    assert all(row["parameter_status"] == "complete" and row["parameters"] for row in rows.values())

    for row in rows.values():
        source = next(source for source in row["sources"]
                      if source["source_id"] == f"mapdl-25r2-{row['command_path'].lower()}")
        assert source["http_status"] == 200
        assert source["final_url"] == source["url"]
        assert len(source["body_sha256"]) == 64
        assert source["login_marker"] is False
        assert has_evidence(row, "parameter_status")
        assert has_evidence(row, "prompts")
        assert {item["parameter"] for item in row["prompts"]} == {
            item["name"] for item in row["parameters"]
        }

    reviewed = (MAPDL_PACK / "reviewed.json").read_bytes()
    manifest = json.loads((MAPDL_PACK / "manifest.json").read_text(encoding="utf-8"))
    assert b"\r" not in reviewed
    assert manifest["reviewed_sha256"] == hashlib.sha256(reviewed).hexdigest()


def test_round10_literal_choices_render_and_context_defaults_stay_unresolved():
    rows = {row["command_path"]: row for row in load_pack("mechanical-apdl", "25.2")["commands"]}
    assert render_command(rows["PRED"]).text == "PRED,AUTO,,OFF\n"
    assert render_command(rows["TIMINT"]).text == "TIMINT,ON,ALL\n"
    assert rows["LNSRCH"]["parameters"][0]["choices"] == ["OFF", "ON", "AUTO"]
    assert rows["LNSRCH"]["parameters"][0]["default"] == {"kind": "context"}
    assert rows["MODOPT"]["parameters"][1]["required"] is True
    assert rows["MODOPT"]["parameters"][7]["constraints"] == {"min": 0, "max": 16}
    for path, name in (("ANTYPE", "Antype"), ("OUTRES", "Freq"), ("NSEL", "VMAX")):
        parameter = next(item for item in rows[path]["parameters"] if item["name"] == name)
        assert parameter["default"]["kind"] == "context"
        assert not render_command(rows[path]).ready


@pytest.mark.parametrize("path", ["/PREP7", "FINISH", "/POST1", "/SOLU", "/POST26"])
def test_documented_mapdl_no_argument_signatures(path):
    commands = load_pack("mechanical-apdl", "25.2")["commands"]
    row = next(item for item in commands if item["command_path"] == path)
    result = render_command(row)
    assert result.ready
    assert result.text == path + "\n"
    assert result.warnings
    assert row["mode_scope"] == "unknown"
    assert not render_command(row, {"unexpected": "value"}).ready


def test_empty_signature_requires_a_locator():
    row = load_pack("mechanical-apdl", "25.2")["commands"][0]
    source = {"source_id": "s", "release": "25.2"}
    fact = {
        "command_id": row["command_id"], "command_path": row["command_path"],
        "kind": "executable", "mode_scope": "unknown", "source_id": "s",
        "locator": "heading", "parameter_status": "complete",
        "parameters": [], "prompts": [],
    }
    with pytest.raises(ValueError, match="explicit evidence"):
        apply_reviewed({"commands": [row]}, {
            "schema_version": 1, "sources": [source], "records": [fact],
        })


def test_solve_optional_linear_perturbation_action():
    commands = load_pack("mechanical-apdl", "25.2")["commands"]
    row = next(item for item in commands if item["command_path"] == "SOLVE")
    assert render_command(row).text == "SOLVE\n"
    assert render_command(row).provenance == {"Action": "omitted"}
    assert render_command(row, {"Action": "ELFORM"}).text == "SOLVE,ELFORM\n"
    assert not render_command(row, {"Action": "OTHER"}).ready


def test_allsel_documented_defaults_and_choices():
    commands = load_pack("mechanical-apdl", "25.2")["commands"]
    row = next(item for item in commands if item["command_path"] == "ALLSEL")
    assert render_command(row).text == "ALLSEL,ALL,ALL\n"
    result = render_command(row, {"LabT": "BELOW", "Entity": "AREA"})
    assert result.text == "ALLSEL,BELOW,AREA\n"
    assert not render_command(row, {"Entity": "UNKNOWN"}).ready


@pytest.mark.parametrize("path,name", [("MAT", "MAT"), ("TYPE", "ITYPE"), ("REAL", "NSET")])
def test_attribute_pointer_defaults(path, name):
    commands = load_pack("mechanical-apdl", "25.2")["commands"]
    row = next(item for item in commands if item["command_path"] == path)
    assert render_command(row).text == f"{path},1\n"
    assert render_command(row, {name: 4}).text == f"{path},4\n"


def test_complete_amesh_signature_keeps_contextual_fields_unrenderable():
    commands = load_pack("mechanical-apdl", "25.2")["commands"]
    row = next(item for item in commands if item["command_path"] == "AMESH")
    defaults = {item["name"]: item["default"] for item in row["parameters"]}
    assert defaults == {
        "NA1": {"kind": "unknown"},
        "NA2": {"kind": "context"},
        "NINC": {"kind": "literal", "value": 1},
    }
    assert row["parameter_status"] == "complete"
    assert not render_command(row).ready
