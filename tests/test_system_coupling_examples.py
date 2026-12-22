import ast
from copy import deepcopy

from ansys_journal_studio.core.commands.packs import load_pack
from ansys_journal_studio.core.commands.render import render_command
from ansys_journal_studio.core.commands.workflows import ordered_stages
from ansys_journal_studio.gui.i18n import catalog


def example(name):
    return next(row for row in load_pack("system-coupling", "25.2")["commands"]
                if row["command_path"] == name)


def test_participant_input_file_form():
    row = example("AddParticipant")
    assert not render_command(row).ready
    result = render_command(row, {"InputFile": "model.scp"})
    assert result.text == "AddParticipant(InputFile='model.scp')\n"
    assert result.provenance["PythonScript"] == "omitted"
    assert result.warnings
    result = render_command(row, {"InputFile": "model.scp", "PythonScript": "solver.py"})
    assert result.ready
    assert not render_command(row, {"Executable": "solver.exe"}).ready


def test_interface_reference_form_and_validation():
    row = example("AddInterface")
    values = {"SideOneParticipant": "fluent", "SideOneRegions": ["wall"],
              "SideTwoParticipant": "forte", "SideTwoRegions": ["Wall"]}
    result = render_command(row, values)
    assert result.ready and result.warnings
    call = ast.parse(result.text).body[0].value
    assert isinstance(call.keywords[0].value, ast.Name)
    assert call.keywords[0].value.id == "fluent"
    assert not render_command(row, {**values, "SideOneParticipant": "x();bad"}).ready
    assert not render_command(row, {**values, "SideTwoRegions": [1]}).ready


def test_solve_bare_form_requires_evidence_and_scope():
    row = example("Solve")
    assert render_command(row).text == "Solve()\n"
    assert not render_command(row, {"Count": 2}).ready
    changed = deepcopy(row)
    changed["field_evidence"] = [
        item for item in changed["field_evidence"]
        if item["field"] != "extensions.documented_subset"
    ]
    assert not render_command(changed).ready
    changed = deepcopy(row)
    changed["product_id"] = "other"
    assert not render_command(changed).ready


def test_transfer_uses_existing_interface_and_side_variables():
    row = example("AddDataTransfer")
    values = {"Interface": "iName", "TargetSide": "One",
              "SideOneVariable": "heatflow", "SideTwoVariable": "HEATR"}
    result = render_command(row, values)
    assert result.text == (
        "AddDataTransfer(Interface=iName, TargetSide='One', "
        "SideOneVariable='heatflow', SideTwoVariable='HEATR')\n"
    )
    assert not render_command(row, {**values, "TargetSide": "Three"}).ready
    assert not render_command(row, {**values, "Interface": "get_interface()"}).ready


def test_forte_fluent_workflow_uses_direct_source_and_bilingual_labels():
    pack = load_pack("system-coupling", "25.2")
    flow = next(item for item in pack["workflow_packs"]
                if item["id"] == "system-coupling-25r2-forte-fluent-example")
    source = flow["sources"][0]
    assert source["http_status"] == 200
    assert len(source["body_sha256"]) == 64
    assert [stage["commands"][0] for stage in ordered_stages(flow)] == [
        "system-coupling.25r2.AddParticipant", "system-coupling.25r2.AddInterface",
        "system-coupling.25r2.AddDataTransfer", "system-coupling.25r2.Solve",
    ]
    for language in ("en", "tr"):
        labels = catalog(language)
        assert flow["label_key"] in labels
        assert all(stage["label_key"] in labels for stage in flow["stages"])
