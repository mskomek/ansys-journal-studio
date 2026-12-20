"""Verify the documented AQWA GLOB scalar records."""

from ansys_journal_studio.core.commands.packs import load_pack
from ansys_journal_studio.core.commands.render import render_command
from ansys_journal_studio.core.commands.workflows import project_workflows
from ansys_journal_studio.gui.command_insertion import _document_dialect


def test_glob_records_use_documented_defaults_and_columns():
    rows = {row["command_path"]: row for row in load_pack("aqwa", "25.2")["commands"]}
    for name, default in (("DPTH", "1000.0"), ("DENS", "1025.0"), ("ACCG", "9.81")):
        row = rows[name]
        assert _document_dialect(row) == "aqwa-input"
        assert not render_command(row).ready
        result = render_command(row, {"End": True})
        assert result.ready and result.warnings
        assert result.text[1:4] == "END"
        assert result.text[4:6] == "  "
        assert result.text[6:10] == name
        assert result.text[10:20].strip() == default
        assert result.provenance["Value"] == "documented literal"
        assert not render_command(row, {"End": False, "Value": 0}).ready
        assert not render_command(row, {"End": True, "UserId": "A\n"}).ready
    result = render_command(rows["DPTH"], {"End": False, "UserId": "01", "Value": 12.5})
    assert result.text == "    01DPTH      12.5\n"


def test_glob_scalars_are_optional_workflow_members():
    pack = load_pack("aqwa", "25.2")
    flows, _ = project_workflows(pack["commands"], pack["workflow_packs"])
    flow = next(item for item in flows if item["id"] == "aqwa-25r2-glob-scalars")
    stage, = flow["stages"]
    assert stage["optional"]
    assert {row["command_path"] for row in stage["commands"]} == {"DPTH", "DENS", "ACCG"}
    assert not flow["edges"]
