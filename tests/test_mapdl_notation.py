import pytest

from scripts.build_mapdl_notation import dictionary_links, syntax_fields

from ansys_journal_studio.core.commands.mapdl_notation import add_mapdl_notation, notation_entries
from ansys_journal_studio.core.commands.packs import load_pack
from ansys_journal_studio.core.commands.render import render_command
from ansys_journal_studio.gui.browser_views import documented_fields, search_text


def test_extract_syntax_and_dictionary_links():
    page = b'<div class="refnamediv"><p><span>BF</span>, <em>Node</em>, Lab, --<br>description</p>'
    assert syntax_fields(page, "BF") == (["Node", "Lab", "--"], "parsed")
    assert syntax_fields(page, "BFE") == (None, "name_mismatch")
    assert syntax_fields(b'<div class="refnamediv">BF, A/B<br>', "BF") == (None, "unsupported_fields")
    index = (b'<a href="Hlp_C_CH3.html">Dictionary</a>'
             b'<a href="Hlp_C_BF.html">BF</a><a href="Hlp_C_CH1.html">Next</a>')
    assert dictionary_links(index) == {"BF": {"Hlp_C_BF.html"}}


def test_notation_is_read_only_and_rejects_invalid_sources():
    dictionary = {"labels": ["BF"]}
    entry = {"name": "BF", "page": "Hlp_C_BF.html", "sha256": "a" * 64,
             "status": "parsed", "fields": ["Node", "Lab"]}
    index = {"schema_version": 1, "release": "25.2", "source_sha256": "b" * 64,
             "source_url": "https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/ans_cmd/Hlp_C_CmdTOC.html",
             "entries": [entry]}
    original = {"command_path": "BF", "parameter_status": "unknown",
                "sources": [], "field_evidence": []}
    row = add_mapdl_notation({"commands": [original]}, index, dictionary)["commands"][0]
    assert row["parameter_status"] == "unknown"
    assert documented_fields(row) == [{"name": "Node"}, {"name": "Lab"}]
    assert "extensions" not in original
    entry["page"] = "../unsafe.html"
    with pytest.raises(ValueError):
        notation_entries(index, dictionary)


def test_shipped_mapdl_reference_fields_are_searchable_without_enabling_rendering():
    rows = {r["command_path"]: r for r in load_pack("mechanical-apdl", "25.2")["commands"]}
    assert documented_fields(rows["ESIZE"]) == [{"name": "SIZE"}, {"name": "NDIV"}]
    assert "ndiv" in search_text(rows["ESIZE"])
    assert not render_command(rows["ESIZE"]).ready
    assert rows["ESIZE"]["parameter_status"] == "partial"
    assert documented_fields(rows["MSHAPE"]) == []
