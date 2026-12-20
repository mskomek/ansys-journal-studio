"""Verify Workbench's documented keyword calls and optional omissions."""

from copy import deepcopy

from ansys_journal_studio.core.commands.packs import load_pack
from ansys_journal_studio.core.commands.render import render_command


def test_workbench_project_lookups():
    pack = load_pack("workbench", "25.2")
    rows = {row["command_path"]: row for row in pack["commands"]}
    template = rows["GetTemplate"]
    assert not render_command(template).ready
    result = render_command(template, {"TemplateName": "Static Structural"})
    assert result.text == "GetTemplate(TemplateName='Static Structural')\n"
    assert result.provenance["Solver"] == "omitted"
    assert render_command(template, {"TemplateName": "Static Structural", "Solver": "ANSYS"}).text == (
        "GetTemplate(TemplateName='Static Structural', Solver='ANSYS')\n"
    )
    assert render_command(rows["GetSystem"], {"Name": "SYS"}).text == "GetSystem(Name='SYS')\n"
    assert render_command(rows["Open"], {"FilePath": "project.wbpj"}).text == "Open(FilePath='project.wbpj')\n"
    assert render_command(rows["Save"]).text == "Save()\n"
    assert render_command(rows["Save"], {"Overwrite": False}).text == "Save(Overwrite=False)\n"
    unverified = deepcopy(template)
    unverified["field_evidence"] = [e for e in unverified["field_evidence"]
                                    if e["field"] != "parameters.Solver.omission"]
    assert not render_command(unverified, {"TemplateName": "Static Structural"}).ready
    assert not render_command(template, {"TemplateName": "x", "Unexpected": "y"}).ready
