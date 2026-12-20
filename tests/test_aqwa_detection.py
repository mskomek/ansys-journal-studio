"""Detection and lint coverage for documented AQWA input records."""

from ansys_journal_studio.core.ansys_lint.api import lint_text
from ansys_journal_studio.core.ansys_lint.detection import detect
from ansys_journal_studio.core.commands.packs import load_pack
from ansys_journal_studio.core.commands.render import render_command


def test_detect_glob_and_report_lint_boundary():
    record = load_pack("aqwa", "25.2")["commands"][0]
    result = render_command(record, {"End": True})
    assert result.ready
    for name, text in (("input.txt", result.text),
                       ("input.dat", "          GLOB\n" + result.text)):
        outcome = detect(name, text)
        assert (outcome.product, outcome.dialect) == ("aqwa", "aqwa-input")
        finding = lint_text(text, file_name=name).diagnostics[0]
        assert finding.code == "AQWA_INPUT_COVERAGE"


def test_detection_requires_fixed_columns_and_context():
    assert detect("notes.txt", "DPTH 1000.0\n").dialect != "aqwa-input"
    assert detect("notes.txt", "       DPTH    1000.0\n").dialect != "aqwa-input"
    assert detect("notes.txt", "          GLOB\n       DPTH    1000.0\n").dialect != "aqwa-input"


def test_glob_requires_si_evidence():
    record = load_pack("aqwa", "25.2")["commands"][0]
    record["extensions"]["units"] = "other"
    assert not render_command(record, {"End": True}).ready
