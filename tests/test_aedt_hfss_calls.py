"""Check documented HFSS calls and the recorded design sequence."""

from ansys_journal_studio.core.commands.packs import load_pack
from ansys_journal_studio.core.commands.render import render_command
from ansys_journal_studio.core.commands.workflows import ordered_stages
from ansys_journal_studio.gui.command_insertion import _document_dialect
from ansys_journal_studio.gui.i18n import catalog


def test_hfss_native_calls():
    pack = load_pack("aedt", "25.2")
    rows = {row["command_path"]: row for row in pack["commands"]}
    assert pack["inventory_status"] == "PARTIAL"
    assert len(rows) == 14
    assert render_command(rows["oDesktop.NewProject"]).text == "oProject = oDesktop.NewProject()\n"
    assert render_command(rows["oDesktop.OpenProject"], {"FileName": "D:/a.aedt"}).text == (
        "oDesktop.OpenProject('D:/a.aedt')\n"
    )
    insert = rows["oProject.InsertDesign"]
    assert insert["parameters"][-1]["default"] == {"kind": "required"}
    values = {"DesignType": "HFSS", "DesignName": "Design1", "SolutionType": "DrivenModal"}
    assert render_command(insert, values).text == (
        "oProject.InsertDesign('HFSS', 'Design1', 'DrivenModal', '')\n"
    )
    assert not render_command(insert, {**values, "EmptyArgument": "x"}).ready
    assert not render_command(insert, {**values, "SolutionType": "Unknown"}).ready
    assert not render_command(rows["oDesktop.OpenProject"]).ready
    assert render_command(rows["oProject.SetActiveDesign"], {"DesignName": "Design1"}).text == (
        "oDesign = oProject.SetActiveDesign('Design1')\n"
    )
    assert render_command(rows["oDesign.SetActiveEditor"], {"EditorName": "3D Modeler"}).text == (
        "oEditor = oDesign.SetActiveEditor('3D Modeler')\n"
    )
    assert render_command(rows["oProject.Save"]).text == "oProject.Save()\n"
    assert render_command(rows["oProject.SaveAs"], {"NewName": "D:/a.aedt", "OverWriteOK": False}).text == (
        "oProject.SaveAs('D:/a.aedt', False)\n"
    )
    assert render_command(rows["oProject.AnalyzeAll"]).text == "oProject.AnalyzeAll()\n"
    assert all(row["verification_status"] == "documented" for row in rows.values())
    assert all(_document_dialect(row) == "aedt-python" for row in rows.values())


def test_result_binding_requires_evidence_and_a_safe_identifier():
    row = load_pack("aedt", "25.2")["commands"][0]
    row["extensions"]["result_binding"] = "x; dangerous()"
    assert not render_command(row).ready


def test_fixed_argument_requires_evidence():
    row = next(row for row in load_pack("aedt", "25.2")["commands"]
               if row["command_path"] == "oProject.InsertDesign")
    row["field_evidence"] = [item for item in row["field_evidence"]
                             if item["field"] != "parameters.EmptyArgument.fixed"]
    assert not render_command(row, {
        "DesignType": "HFSS", "DesignName": "Design1", "SolutionType": "DrivenModal"
    }).ready
    row["extensions"]["result_binding"] = "project"
    row["field_evidence"] = [item for item in row["field_evidence"]
                             if item["field"] != "extensions.result_binding"]
    assert not render_command(row).ready


def test_hfss_example_order_and_labels():
    pack = load_pack("aedt", "25.2")
    flow = next(item for item in pack["workflow_packs"] if item["id"] == "aedt-25r2-hfss-design")
    stages = ordered_stages(flow)
    assert [stage["commands"][0] for stage in stages] == [
        "aedt.25r2.oDesktop.NewProject", "aedt.25r2.oProject.InsertDesign",
        "aedt.25r2.oProject.SetActiveDesign", "aedt.25r2.oDesign.SetActiveEditor",
    ]
    for language in ("en", "tr"):
        labels = catalog(language)
        assert flow["label_key"] in labels
        assert all(stage["label_key"] in labels for stage in stages)


def test_hfss_property_signatures_and_bilingual_workflow():
    pack = load_pack("aedt", "25.2")
    rows = {row["command_path"]: row for row in pack["commands"]}
    assert render_command(rows["oDesktop.GetActiveProject"]).text == (
        "oProject = oDesktop.GetActiveProject()\n"
    )
    assert render_command(rows["p.GetChildObject"], {
        "object_path": "hfss/excitations/1"
    }).text == "p.GetChildObject('hfss/excitations/1')\n"
    assert render_command(rows["port.GetPropNames"]).text == "port.GetPropNames(True)\n"
    assert render_command(rows["port.GetPropNames"], {
        "bIncludeReadOnly": False
    }).text == "port.GetPropNames(False)\n"
    assert render_command(rows["port.GetPropValue"], {
        "Property Path": "deembed"
    }).text == "port.GetPropValue('deembed')\n"
    assert render_command(rows["port.SetPropValue"], {
        "Property Path": "deembed", "Data": "True"
    }).text == "port.SetPropValue('deembed', 'True')\n"
    assert render_command(rows["oProject.GetProperties"], {
        "PropTab": "ProjectVariableTab", "PropServer": "oProject"
    }).text == "oProject.GetProperties('ProjectVariableTab', 'oProject')\n"

    flow = next(item for item in pack["workflow_packs"]
                if item["id"] == "aedt-25r2-hfss-port-properties")
    stages = ordered_stages(flow)
    assert [stage["commands"][0] for stage in stages] == [
        "aedt.25r2.p.GetChildObject", "aedt.25r2.port.GetPropNames",
        "aedt.25r2.port.GetPropValue", "aedt.25r2.port.SetPropValue",
        "aedt.25r2.port.GetPropValue",
    ]
    for language in ("en", "tr"):
        labels = catalog(language)
        assert flow["label_key"] in labels
        assert all(stage["label_key"] in labels for stage in stages)
