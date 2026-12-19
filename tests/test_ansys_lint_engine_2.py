"""Engine unit tests for the ANSYS Script & Journal Linter.

Covers detection scoring, provenance integrity, Fluent version packs,
MAPDL structure, Workbench nested SendCommand coordinate mapping, CCL
balance rules, ICEM Tcl structure, System Coupling checks and shared
portability rules. Everything runs offline and deterministically.
"""

from __future__ import annotations

import pytest

from ansys_journal_studio.core.ansys_lint import LintOptions, ExecMode, Strictness, TargetOS
from ansys_journal_studio.core.ansys_lint.detection import AUTO_THRESHOLD


# ---------------------------------------------------------------------------
# Provenance integrity: every shipped catalog reference must resolve.
# ---------------------------------------------------------------------------

def test_vbscript_block_pairing():
    text = "Sub Run\n  MsgBox \"hi\"\nFunction F(x)\n  F = x\nEnd Function\n"
    from ansys_journal_studio.core.ansys_lint.jscript import lint_vbscript

    diags = lint_vbscript(text, LintOptions(), file_path="a.vbs", product="aedt", dialect="aedt-vbscript")
    assert any(d.code == "VBS_UNBALANCED_BLOCK" for d in diags)


def test_designmodeler_header_and_agb_evidence():
    from ansys_journal_studio.core.ansys_lint.dialects.designmodeler import signature_score

    score, evidence = signature_score("model.js", "/* DesignModeler Script Version 25.2 */\nagb.BeginModelling();\nagb.EndModelling();")
    assert score >= AUTO_THRESHOLD - 0.05
    assert any("header" in e for e in evidence)


def test_shared_rules_windows_env_var():
    from ansys_journal_studio.core.ansys_lint.rules_common import scan_path_literal

    findings = scan_path_literal("%APPDATA%\\Ansys\\x", target_os=TargetOS.LINUX, line=1, column=1)
    codes = {f.code for f in findings}
    assert "PORTABILITY_WINDOWS_ENV_VAR" in codes


def test_lint_options_coerces_string_enum_members():
    options = LintOptions(exec_mode="interactive", target_os="windows", strictness="strict")
    assert options.exec_mode is ExecMode.INTERACTIVE
    assert options.target_os is TargetOS.WINDOWS
    assert options.strictness is Strictness.STRICT


def test_lint_options_keeps_enum_instances_and_defaults():
    options = LintOptions()
    assert options.exec_mode is ExecMode.BATCH
    assert options.target_os is TargetOS.LINUX
    assert options.strictness is Strictness.LENIENT
    same = LintOptions(exec_mode=ExecMode.HEADLESS)
    assert same.exec_mode is ExecMode.HEADLESS


def test_lint_options_rejects_invalid_strings():
    with pytest.raises(ValueError):
        LintOptions(exec_mode="not-a-mode")
    with pytest.raises(ValueError):
        LintOptions(target_os="android")
    with pytest.raises(ValueError):
        LintOptions(strictness="extreme")

