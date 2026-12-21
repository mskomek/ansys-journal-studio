from copy import deepcopy

import pytest

from ansys_journal_studio.core.commands.packs import load_pack
from ansys_journal_studio.core.commands.serializers import serialize
from ansys_journal_studio.core.commands.render import render_command


def fixture(language="tui", path="/example/set", product="fluent"):
    fields = ["command_path", "kind", "parameter_status", "prompts",
              "parameters.count.type", "parameters.count.default",
              "parameters.flag.type", "parameters.flag.default", "extensions.call_style"]
    return {
        "command_id": "fixture", "product_id": product, "version_id": "test",
        "mode_scope": "test", "language": language, "command_path": path,
        "kind": "executable", "parameter_status": "complete", "verification_status": "documented",
        "parameters": [
            {"name": "count", "type": "integer", "required": True,
             "default": {"kind": "literal", "value": 0}, "constraints": {"min": 0}},
            {"name": "flag", "type": "boolean", "required": False,
             "default": {"kind": "literal", "value": False}},
        ],
        "prompts": [{"id": "a", "parameter": "count", "next": "b"},
                    {"id": "b", "parameter": "flag"}], "prompt_start": "a",
        "extensions": {"call_style": "positional"},
        "sources": [{"source_id": "fixture", "url": "https://example.org/test",
                     "release": "test"}],
        "field_evidence": [{"field": field, "source_id": "fixture", "level": "documented",
                            "locator": "synthetic test fixture"} for field in fields],
    }


def test_tui_defaults_validation_and_no_mutation():
    row = fixture()
    before = deepcopy(row)
    result = render_command(row)
    assert result.text == "/example/set 0 no\n"
    assert result.provenance == {"count": "documented literal", "flag": "documented literal"}
    assert result.warnings
    assert row == before
    assert not render_command(row, {"count": -1}).ready
    assert not render_command(row, {"count": False}).ready
    row["field_evidence"] = []
    assert not render_command(row).ready


def test_conditional_and_unresolved_values():
    row = fixture()
    row["prompts"][0]["branches"] = {"0": ""}
    assert render_command(row).text == "/example/set 0\n"
    assert not render_command(row, {"flag": True}).ready
    row["parameters"][0]["default"] = {"kind": "runtime"}
    assert not render_command(row).ready
    assert render_command(row, {"count": 1}).text == "/example/set 1 no\n"


def test_serializers_and_unsupported_input():
    row = fixture("apdl", "EXAMPLE", "mechanical-apdl")
    assert not render_command(row).ready
    row["parameters"][1].update(type="integer", default={"kind": "literal", "value": 1})
    assert render_command(row).text == "EXAMPLE,0,1\n"
    assert render_command(fixture("python", "module.example")).text == "module.example(0, False)\n"
    assert render_command(fixture("scheme", "example")).text == "(example 0 #f)\n"
    row = fixture()
    row["parameters"][0]["type"] = "string"
    row["parameters"][0]["default"] = {"kind": "required"}
    assert not render_command(row, {"count": 'a"\n/exit'}).ready
    assert render_command(row, {"count": "a b"}).text == '/example/set "a b" no\n'
    assert not render_command(fixture("unknown")).ready


def test_tui_list_requires_documented_termination():
    row = fixture()
    row["parameters"][0] = {
        "name": "count", "type": "list", "required": True,
        "default": {"kind": "required"}, "constraints": {"item_type": "integer"},
    }
    row["prompts"][0]["repeat"] = True
    assert not render_command(row, {"count": [1, 2]}).ready
    row["extensions"]["tui_list_terminator"] = "()"
    row["field_evidence"].append({
        "field": "extensions.tui_list_terminator", "source_id": "fixture",
        "level": "documented", "locator": "synthetic fixture",
    })
    assert render_command(row, {"count": [1, 2]}).text == "/example/set 1 2 () no\n"
    assert not render_command(row, {"count": [True]}).ready


def test_mapdl_title_serializes_safe_text_without_inventing_quotes():
    parameter = {"name": "Title", "type": "string"}

    def render(value):
        return serialize("apdl", "/TITLE", [(parameter, value, False)], {}, lambda _field: True)

    assert render("Load case 1") == "/TITLE,Load case 1\n"
    assert render("Test-1: modal") == "/TITLE,Test-1: modal\n"
    for unsafe in ("x" * 73, "a,b", "a!b", "a$b", "a%b", "a\nb", "a\"b"):
        try:
            render(unsafe)
        except ValueError as exc:
            assert "MAPDL title" in str(exc)
        else:
            raise AssertionError("unsafe title was serialized")


@pytest.mark.parametrize(
    ("command_path", "values", "expected"),
    [
        ("SAVE", {"Fname": "run files/model", "Ext": "db"},
         "SAVE,'run files/model',db,,ALL\n"),
        ("RESUME", {"Fname": r"D:\runs\model backup", "Ext": "db", "KNOPLOT": 1},
         "RESUME,'D:\\runs\\model backup',db,,0,1\n"),
    ],
)
def test_mapdl_save_resume_render_golden(command_path, values, expected):
    commands = load_pack("mechanical-apdl", "25.2")["commands"]
    command = next(row for row in commands if row["command_path"] == command_path)
    assert render_command(command, values).text == expected


@pytest.mark.parametrize(
    ("parameter", "value"),
    [
        ("Fname", "bad,name"),
        ("Fname", "bad!name"),
        ("Fname", "bad$name"),
        ("Fname", "bad%name"),
        ("Fname", "bad*name"),
        ("Fname", "bad?name"),
        ("Fname", "bad'name"),
        ("Fname", 'bad"name'),
        ("Fname", "bad\nname"),
        ("Fname", "bad\rname"),
        ("Fname", "bad\tname"),
        ("Fname", "bad\x00name"),
        ("Fname", "bad\x1fname"),
        ("Fname", "bad\x7fname"),
        ("Fname", "café"),
        ("Fname", "x" * 249),
        ("Ext", "bad/name"),
        ("Ext", "bad\\name"),
        ("Ext", "bad:name"),
        ("Ext", "bad,name"),
        ("Ext", "bad!nam"),
        ("Ext", "bad$nam"),
        ("Ext", "bad%nam"),
        ("Ext", "bad'nam"),
        ("Ext", 'bad"nam'),
        ("Ext", "bad\nnam"),
        ("Ext", "bad\tnam"),
        ("Ext", "bad\x00nam"),
        ("Ext", "x" * 9),
    ],
)
@pytest.mark.parametrize("command_path", ["SAVE", "RESUME"])
def test_mapdl_save_resume_rejects_unsafe_file_values(parameter, value, command_path):
    command = next(row for row in load_pack("mechanical-apdl", "25.2")["commands"]
                   if row["command_path"] == command_path)
    supplied = {"Fname": "model", "Ext": "db", parameter: value}
    if command_path == "RESUME":
        supplied["KNOPLOT"] = 1
    assert not render_command(command, supplied).ready


def test_mapdl_save_resume_defaults_remain_unresolved():
    commands = {row["command_path"]: row
                for row in load_pack("mechanical-apdl", "25.2")["commands"]}
    assert not render_command(commands["SAVE"]).ready
    assert not render_command(commands["RESUME"]).ready
