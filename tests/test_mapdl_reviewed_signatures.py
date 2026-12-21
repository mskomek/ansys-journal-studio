import pytest

from ansys_journal_studio.core.commands.packs import load_pack
from ansys_journal_studio.core.commands.render import render_command
from ansys_journal_studio.core.commands.reviewed import apply_reviewed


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
