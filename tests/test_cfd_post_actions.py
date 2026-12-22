"""Check conservative CFD-Post action serialization."""

import pytest

from ansys_journal_studio.core.commands.cfd_post import serialize_action
from ansys_journal_studio.core.commands.packs import load_pack
from ansys_journal_studio.core.commands.render import render_command


def test_action_arguments():
    path = ({"name": "filename", "type": "path"}, "results/run.res", False)
    step = ({"name": "timestep", "type": "integer"}, 3, False)
    assert serialize_action(">load", []) == ">load\n"
    assert serialize_action(">load", [path, step]) == (
        ">load filename=results/run.res, timestep=3\n"
    )


@pytest.mark.parametrize("value", ["x, timestep=4", "x\n>exit", "$variable", "a b", ""])
def test_unsafe_filenames_are_rejected(value):
    with pytest.raises(ValueError, match="filename"):
        serialize_action(">load", [({"name": "filename", "type": "path"}, value, False)])


def test_action_and_argument_names_are_validated():
    with pytest.raises(ValueError):
        serialize_action(">load\n>exit", [])
    with pytest.raises(ValueError):
        serialize_action(">load", [({"name": "filename=bad", "type": "path"}, "x", False)])


def test_documented_session_actions():
    rows = {row["command_path"]: row for row in load_pack("cfd-post", "25.2")["commands"]}
    assert render_command(rows[">load"]).text == ">load\n"
    result = render_command(rows[">load"], {"filename": "run.res", "timestep": 3})
    assert result.text == ">load filename=run.res, timestep=3\n"
    assert render_command(rows[">load"], {"timestep": 4}).text == ">load timestep=4\n"
    assert render_command(rows[">readsession"], {"filename": "run.cse"}).text == (
        ">readsession filename=run.cse\n"
    )
    assert not render_command(rows[">load"], {"filename": "x\n>exit"}).ready
    assert not render_command(rows[">load"], {"timestep": "3"}).ready
    assert render_command(rows[">savestate"], {"mode": "none", "filename": "out.cst"}).text == (
        ">savestate mode=none, filename=out.cst\n"
    )
    assert render_command(rows[">readstate"], {
        "mode": "append", "filename": "in.cst", "load": False
    }).text == ">readstate mode=append, filename=in.cst, load=false\n"
    assert not render_command(rows[">readstate"], {"load": True}).ready
    assert not render_command(rows[">savestate"], {"mode": "invalid"}).ready
    assert all(row["verification_status"] == "documented" for row in rows.values())


def test_cfd_post_document_dialect():
    from ansys_journal_studio.gui.command_insertion import _document_dialect

    assert _document_dialect({"language": "cfd-post", "product_id": "cfd-post"}) == "cfd-post-session"
    assert not _document_dialect({"language": "cfd-post", "product_id": "cfx"})


def test_documented_print_action():
    row = next(row for row in load_pack("cfd-post", "25.2")["commands"]
               if row["command_path"] == ">print")
    omitted = render_command(row)
    assert omitted.text == ">print\n"
    assert omitted.provenance == {"filename": "omitted"}
    assert "HARDCOPY must exist before printing." in omitted.warnings
    assert render_command(row, {"filename": "out/image.jpg"}).text == ">print out/image.jpg\n"
    assert not render_command(row, {"filename": "out.jpg\n>exit"}).ready
    assert not render_command(row, {"filename": "a b.jpg"}).ready
    with pytest.raises(ValueError, match="positional"):
        serialize_action(">load", [], "positional")


def test_documented_chart_action():
    row = next(row for row in load_pack("cfd-post", "25.2")["commands"]
               if row["command_path"] == ">chart")
    assert not render_command(row).ready
    result = render_command(row, {"objectname": "Chart1"})
    assert result.text == ">chart Chart1\n"
    assert "The named Chart object must exist." in result.warnings
    for name in ("Chart 1", "Chart1\n>exit", "Chart1,foo"):
        assert not render_command(row, {"objectname": name}).ready


def test_directly_documented_import_delete_and_turbo_post_actions():
    rows = {row["command_path"]: row for row in load_pack("cfd-post", "25.2")["commands"]}
    assert render_command(rows[">import"], {
        "type": "Generic", "filename": "field.csv", "object name": "Surface1",
        "boundary": "Wall", "conserve flux": "true",
    }).text == (
        ">import type=Generic, filename=field.csv, object name=Surface1, "
        "boundary=Wall, conserve flux=true\n"
    )
    assert render_command(rows[">delete"], {
        "objectnamelist": ["Chart1", "Chart2"]
    }).text == ">delete Chart1, Chart2\n"
    assert not render_command(rows[">delete"], {
        "objectnamelist": ["Chart1\n>exit"]
    }).ready
    assert render_command(rows[">turbo init"]).text == ">turbo init\n"
    assert render_command(rows[">turbo more vars"]).text == ">turbo more vars\n"


def test_partial_actions_do_not_render():
    rows = {row["command_path"]: row for row in load_pack("cfd-post", "25.2")["commands"]}
    for path in (">export", ">calculate"):
        assert rows[path]["parameter_status"] == "partial"
        assert not render_command(rows[path]).ready


def test_full_import_signature_is_searchable():
    from ansys_journal_studio.gui.browser_views import search_text

    row = next(row for row in load_pack("cfd-post", "25.2")["commands"]
               if row["command_path"] == ">import")
    assert "conserve flux" in search_text(row)
    assert row["parameter_status"] == "complete"
    assert row["parameters"][0]["choices"] == ["Ansys", "Generic"]
