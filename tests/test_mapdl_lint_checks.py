from ansys_journal_studio.core.ansys_lint.api import lint_text
from ansys_journal_studio.core.ansys_lint.model import LintOptions
from ansys_journal_studio.core.commands.lint import apply_shipped_checks
from ansys_journal_studio.core.commands.mapdl_lint import check_mapdl_lines
from ansys_journal_studio.core.commands.packs import load_pack


def test_mapdl_literal_choices_are_scoped_and_linked():
    records = load_pack("mechanical-apdl", "25.2")["commands"]
    text = "! MSHAPE,9\nMSHAPE,1,3D\n  MSHAPE, 9,2D ! note\nMSHAPE,KEYVAR,3D\n"
    findings = check_mapdl_lines(text, records, version="25.2", file_path="model.dat")
    assert [(d.code, d.line, d.column) for d in findings] == [("COMMAND_VALUE_INVALID", 3, 11)]
    assert findings[0].source_url.endswith("Hlp_C_MSHAPE.html")
    assert findings[0].severity.value == "warning"
    assert not check_mapdl_lines(text, records, version="26.1")


def test_dynamic_and_control_flow_are_skipped():
    records = load_pack("mechanical-apdl", "25.2")["commands"]
    for text in ("MSHAPE,%key%,3D", "MSHAPE,9,3D $ SOLVE",
                 "*IF,flag,EQ,1,THEN\nMSHAPE,9,3D\n*ENDIF",
                 "/INPUT,other\nMSHAPE,9,3D", "MSHAPE,(9),3D"):
        assert not check_mapdl_lines(text, records, version="25.2")


def test_opt_in_mapdl_integration():
    text = "MSHAPE,9,3D\n"
    options = LintOptions(dialect_override="mapdl", force=True)
    result = lint_text(text, file_name="model.dat", options=options)
    assert not any(d.code == "COMMAND_VALUE_INVALID" for d in result.diagnostics)
    apply_shipped_checks(result, text, version="25.2")
    assert any(d.code == "COMMAND_VALUE_INVALID" for d in result.diagnostics)
