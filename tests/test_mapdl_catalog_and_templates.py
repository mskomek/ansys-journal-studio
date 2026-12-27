"""Tests for expanded MAPDL 25.2 command catalog and shipped starter templates."""

from __future__ import annotations

from pathlib import Path

import pytest

from ansys_journal_studio.core.ansys_lint import LintOptions, Severity, Strictness, lint_text
from ansys_journal_studio.core.commands.packs import load_pack

ROOT = Path(__file__).resolve().parents[1]
TEMPLATES_DIR = ROOT / "src" / "ansys_journal_studio" / "templates"

EXPECTED_TEMPLATES = (
    "cfd-post-2025r2-summary.cse.tpl",
    "fluent-2025r2-meshing-tui.jou.tpl",
    "fluent-2025r2-scheme.jou.tpl",
    "fluent-2025r2-solution-tui.jou.tpl",
    "mapdl-2025r2-static-structural.mac.tpl",
    "workbench-2025r2-fluid-study.wbjn.tpl",
)


def test_mapdl_catalog_accepts_common_commands_in_strict_mode() -> None:
    script = "\n".join(
        [
            "/PREP7",
            "ET, 1, BEAM188",
            "SECTYPE, 1, BEAM, RECT",
            "SECDATA, 10, 20",
            "SECOFFSET, CENT",
            "SECNUM, 1",
            "DK, 1, ALL, 0",
            "FK, 2, FY, -100",
            "FINISH",
            "/SOLU",
            "ANTYPE, STATIC",
            "NLGEOM, ON",
            "PSTRES, OFF",
            "LNSRCH, ON",
            "SOLVE",
            "FINISH",
            "/POST1",
            "SET, LAST",
            "SAVE",
            "FINISH",
        ]
    )
    options = LintOptions(strictness=Strictness.STRICT)
    result = lint_text(script, file_name="beam_study.mac", options=options)
    unknown = [d for d in result.diagnostics if d.code == "MAPDL_UNKNOWN_COMMAND"]
    assert unknown == []
    errors = [d for d in result.diagnostics if d.severity == Severity.ERROR]
    assert errors == []


def test_mapdl_command_pack_manifest_matches_updated_catalog() -> None:
    pack = load_pack("mechanical-apdl", "25.2")
    paths = {row["command_path"] for row in pack["commands"]}
    for cmd in ("/SOLU", "DK", "FK", "SECTYPE", "SECDATA", "NLGEOM"):
        assert cmd in paths


def test_all_six_starter_templates_exist() -> None:
    found = sorted(path.name for path in TEMPLATES_DIR.glob("*.tpl"))
    assert found == sorted(EXPECTED_TEMPLATES)


@pytest.mark.parametrize("template_name", EXPECTED_TEMPLATES)
def test_starter_template_lints_without_errors(template_name: str) -> None:
    template_path = TEMPLATES_DIR / template_name
    text = template_path.read_text(encoding="utf-8")
    # Strip trailing ".tpl" so the linter detects the real journal suffix (.jou/.mac/.wbjn/.cse).
    virtual_name = template_name.removesuffix(".tpl")
    result = lint_text(text, file_name=virtual_name, options=LintOptions())
    errors = [d for d in result.diagnostics if d.severity == Severity.ERROR]
    assert errors == [], f"{template_name} produced errors: {errors}"
