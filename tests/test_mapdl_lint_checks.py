from copy import deepcopy

from ansys_journal_studio.core.ansys_lint.api import lint_text
from ansys_journal_studio.core.ansys_lint.model import LintOptions
from ansys_journal_studio.core.commands.lint import apply_shipped_checks, lint_with_registry
from ansys_journal_studio.core.commands.mapdl_lint import check_mapdl_lines
from ansys_journal_studio.core.commands.packs import load_pack


def test_mapdl_literal_choices_are_scoped_and_linked():
    records = load_pack("mechanical-apdl", "25.2")["commands"]
    text = ("! MSHAPE,9\nMSHAPE,1,3D\n  MSHAPE, 9,2D ! note\n"
            "MSHAPE,KEYVAR,DIMVAR\nMSHAPE,1,4D\nMSHAPE,1,2d\n"
            "MSHAPE,1.4,3D\nMSHAPE,1.5,3D\nMSHAPE,1.6,3D\n"
            "MSHAPE,1D0,4D\nMSHAPE,1,'2D'\n")
    findings = check_mapdl_lines(text, records, version="25.2", file_path="model.dat")
    assert [(d.code, d.line, d.column) for d in findings] == [
        ("COMMAND_VALUE_INVALID", 3, 11), ("COMMAND_VALUE_INVALID", 5, 10),
        ("COMMAND_VALUE_INVALID", 9, 8), ("COMMAND_VALUE_INVALID", 10, 12),
    ]
    assert all(d.source_url.endswith("Hlp_C_MSHAPE.html") for d in findings)
    assert all(d.severity.value == "warning" for d in findings)
    assert not check_mapdl_lines(text, records, version="26.1")


def test_enum_choices_without_field_evidence_are_not_checked():
    row = next(r for r in load_pack("mechanical-apdl", "25.2")["commands"]
               if r["command_path"] == "MSHAPE")
    unverified = deepcopy(row)
    unverified["field_evidence"] = [
        item for item in unverified["field_evidence"]
        if item["field"] != "parameters.Dimension.choices"
    ]
    assert not check_mapdl_lines("MSHAPE,1,4D\n", [unverified], version="25.2")


def test_dynamic_and_control_flow_are_skipped():
    records = load_pack("mechanical-apdl", "25.2")["commands"]
    for text in ("MSHAPE,%key%,3D", "MSHAPE,9,3D $ SOLVE",
                 "*IF,flag,EQ,1,THEN\nMSHAPE,9,3D\n*ENDIF",
                 "/INPUT,other\nMSHAPE,9,3D", "MSHAPE,(9),3D"):
        assert not check_mapdl_lines(text, records, version="25.2")


def test_opt_in_mapdl_integration():
    text = "MSHAPE,9,3D\n"
    options = LintOptions(dialect_override="mapdl", force=True, target_version="25.2")
    result = lint_text(text, file_name="model.dat", options=options)
    assert not any(d.code == "COMMAND_VALUE_INVALID" for d in result.diagnostics)
    apply_shipped_checks(result, text, version="25.2")
    assert any(d.code == "COMMAND_VALUE_INVALID" for d in result.diagnostics)
    registered = lint_with_registry(
        text, options=options, records=load_pack("mechanical-apdl", "25.2")["commands"],
        mode="all", file_name="model.dat",
    )
    assert any(d.code == "COMMAND_VALUE_INVALID" for d in registered.diagnostics)


def test_round8_valid_choice_literals_are_accepted():
    records = load_pack("mechanical-apdl", "25.2")["commands"]
    text = ("/CLEAR,NOSTART\n/UNITS,SI\nAUTOTS,ON\nKBC,1,0\n"
            "NPLOT,1\nNUMCMP,NODE\n")
    assert not check_mapdl_lines(text, records, version="25.2")


def test_round8_invalid_numeric_choice_literals_are_reported():
    records = load_pack("mechanical-apdl", "25.2")["commands"]
    text = ("/CLEAR,1\n/UNITS,99\nAUTOTS,42\nKBC,2,0\nNPLOT,2\n"
            "NUMCMP,2\nDELTIM,,,,,1\nNSUBST,10,20,2,2\n"
            "RESUME,case,db,,2,1\n")
    findings = check_mapdl_lines(text, records, version="25.2")
    assert [finding.line for finding in findings] == list(range(1, 10))
    assert all(finding.code == "COMMAND_VALUE_INVALID" for finding in findings)
    assert all(finding.source_url.endswith(
        f"Hlp_C_{finding.source_id.removeprefix('mapdl-25r2-').upper()}.html"
    ) for finding in findings)
    assert {finding.source_id for finding in findings} == {
        "mapdl-25r2-clear", "mapdl-25r2-units", "mapdl-25r2-autots", "mapdl-25r2-kbc",
        "mapdl-25r2-nplot", "mapdl-25r2-numcmp", "mapdl-25r2-deltim",
        "mapdl-25r2-nsubst", "mapdl-25r2-resume",
    }


def test_round8_symbolic_choice_values_are_skipped():
    records = load_pack("mechanical-apdl", "25.2")["commands"]
    text = ("/CLEAR,read_mode\n/UNITS,unit_system\nAUTOTS,time_mode\n"
            "KBC,ramp_key,omega_key\nNPLOT,node_key\nNUMCMP,entity_label\n")
    assert not check_mapdl_lines(text, records, version="25.2")


def test_round10_mapdl_choice_literals_cover_nonlinear_and_transient_controls():
    records = load_pack("mechanical-apdl", "25.2")["commands"]
    accepted = ("NLGEOM,ON\nMSHKEY,2\nLNSRCH,AUTO\nPRED,QUADRATIC,,ON\n"
                "TIMINT,OFF,THERM\nTIMINT,ON,STRUC\n")
    assert not check_mapdl_lines(accepted, records, version="25.2")

    rejected = ("NLGEOM,1\nMSHKEY,3\nLNSRCH,1\nPRED,0\nTIMINT,2\n")
    findings = check_mapdl_lines(rejected, records, version="25.2", file_path="transient.dat")
    assert [(item.code, item.line) for item in findings] == [
        ("COMMAND_VALUE_INVALID", line) for line in range(1, 6)
    ]
    assert {item.source_id for item in findings} == {
        "mapdl-25r2-nlgeom", "mapdl-25r2-mshkey", "mapdl-25r2-lnsrch",
        "mapdl-25r2-pred", "mapdl-25r2-timint",
    }
    assert all(item.file_path == "transient.dat" for item in findings)
    assert all(item.source_url.startswith("https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/")
               for item in findings)
