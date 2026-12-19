import pytest

from scripts.compare_installed_fluent_help import compare_help


def test_gui_help_matches_are_leads_and_ambiguities_are_counted(tmp_path):
    source = tmp_path / "help.xml"
    source.write_text('<book id="flu_help"><sect2 id="file_read-case"/>'
                      '<sect2 id="a_b"/><sect2 id="other"/></book>', encoding="utf-8")
    rows = [{"command_id": "one", "command_path": "/file/read-case"},
            {"command_id": "two", "command_path": "/a/b"},
            {"command_id": "three", "command_path": "/a_b"},
            {"command_id": "four", "command_path": "/missing"}]
    result = compare_help(source, rows, "25.2")
    assert result["matches"] == [{"command_id": "one", "help_id": "file_read-case"}]
    assert result["ambiguous_count"] == 1
    assert result["unmatched_count"] == 1
    assert result["tui_signature_verification"] == "NOT_PERFORMED"


def test_rejects_unrelated_xml(tmp_path):
    source = tmp_path / "other.xml"
    source.write_text('<book id="other"/>', encoding="utf-8")
    with pytest.raises(ValueError, match="Fluent GUI"):
        compare_help(source, [], "25.2")
