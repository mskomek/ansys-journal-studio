import pytest

from scripts.compare_mapdl_dictionary import compare, dictionary_labels


def test_dictionary_comparison_scopes_links_and_deduplicates():
    html = b"""
    <a href="Hlp_C_CH3.html">3. Command Dictionary</a>
    <a href="Hlp_C_PREP7.html">/PREP7</a>
    <a href="Hlp_C_FINISH.html">FINISH</a>
    <a href="Hlp_C_FINISH.html">FINISH</a>
    <a href="../other.html">OTHER</a>
    <a href="Hlp_C_A_TOC.html">A Commands</a>
    <a href="Hlp_C_CH1.html">Chapter 1</a>
    """
    assert dictionary_labels(html) == {"/PREP7", "FINISH"}
    result = compare(html, {"/prep7", "LOCAL"})
    assert result["matched"] == 1
    assert result["missing"] == ["FINISH"]
    assert result["local_only"] == ["LOCAL"]


def test_changed_dictionary_structure_fails_closed():
    with pytest.raises(ValueError, match="section not found"):
        dictionary_labels(b"<html></html>")
