"""Tests for command summary coverage, doc URL extraction, and example journals."""

from pathlib import Path

import pytest

from ansys_journal_studio.core.ansys_lint.api import lint_file
from ansys_journal_studio.core.commands.packs import load_catalog
from ansys_journal_studio.gui.command_summaries import (
    _CURATED_SUMMARIES,
    command_doc_url,
    command_summary_text,
)

ROOT = Path(__file__).resolve().parents[1]

EXAMPLE_JOURNALS = [
    ROOT / "examples/fluent_25r2_pipe_flow/pipe_flow.jou",
    ROOT / "examples/mapdl_25r2_cantilever_beam/cantilever_beam.mac",
    ROOT / "examples/workbench_25r2_fluid_study/fluid_study.wbjn",
    ROOT / "examples/cfd_post_25r2_summary/summary_report.cse",
]


def test_command_summary_text_non_empty_for_all_shipped_commands():
    commands, _workflows = load_catalog()
    assert len(commands) == 7211

    for command in commands:
        summary = command_summary_text(command)
        assert isinstance(summary, str) and summary.strip(), (
            f"Blank summary for {command.get('command_id')}"
        )


def test_curated_summaries_cover_all_undescribed_complete_commands():
    commands, _workflows = load_catalog()
    undescribed_complete = [
        cmd
        for cmd in commands
        if cmd.get("parameter_status") == "complete"
        and not (
            (cmd.get("description") or "").strip()
            or (cmd.get("summary") or "").strip()
            or ((cmd.get("extensions") or {}).get("summary") or "").strip()
            or ((cmd.get("legacy") or {}).get("summary") or "").strip()
        )
    ]
    assert len(undescribed_complete) == 93
    for cmd in undescribed_complete:
        key = (str(cmd.get("product_id") or "").casefold(), str(cmd.get("command_path") or "").strip())
        assert key in _CURATED_SUMMARIES, f"Missing curated summary for {key}"
        assert command_summary_text(cmd) == _CURATED_SUMMARIES[key]


def test_command_summary_precedence_and_doc_url():
    assert command_summary_text({"description": "Explicit desc", "summary": "Other"}) == "Explicit desc"
    assert command_summary_text({"summary": "Explicit summary"}) == "Explicit summary"
    assert command_summary_text({"legacy": {"summary": "Legacy summary"}}) == "Legacy summary"

    fallback = command_summary_text({
        "product_id": "fluent",
        "mode_scope": "meshing",
        "language": "tui",
        "command_path": "/mesh/custom-unlisted",
    })
    assert "Fluent Meshing" in fallback
    assert "/mesh/custom-unlisted" in fallback
    assert "Fluent TUI" in fallback

    assert command_doc_url({
        "sources": [
            {"source_id": "s1", "url": "https://ansyshelp.ansys.com/example"},
            {"source_id": "s2", "url": "https://ansyshelp.ansys.com/second"},
        ]
    }) == "https://ansyshelp.ansys.com/example"
    assert command_doc_url({"sources": []}) == ""
    assert command_doc_url({}) == ""


def test_dialog_and_browser_display_summary_and_doc_url(wx_session):
    pytest.importorskip("wx")
    from ansys_journal_studio.gui.command_edit_dialog import CommandEditDialog
    from ansys_journal_studio.gui.command_pane import CommandBrowserPane
    from ansys_journal_studio.gui.frame import AnsysFrame

    sample = {
        "command_id": "fluent.test.auto_mesh",
        "product_id": "fluent",
        "version_id": "25.2",
        "mode_scope": "meshing",
        "language": "tui",
        "command_path": "/mesh/auto-mesh",
        "kind": "executable",
        "parameter_status": "unknown",
        "verification_status": "documented",
        "parameters": [],
        "sources": [{"source_id": "s1", "url": "https://ansyshelp.ansys.com/auto-mesh"}],
    }

    frame = AnsysFrame()
    dialog = CommandEditDialog(frame, sample)
    pane = CommandBrowserPane(frame, lambda *_args, **_kwargs: None)
    try:
        assert dialog.summary_label is not None
        assert "volume mesh" in dialog.summary_label.GetLabel().casefold()
        assert dialog.doc_url_label is not None
        assert dialog.doc_url_label.GetLabel() == "Docs: https://ansyshelp.ansys.com/auto-mesh"

        pane.set_commands([sample])
        pane.set_view("az")
        pane.tree.SelectItem(pane._nodes[("command", "fluent.test.auto_mesh")])
        help_text = pane.help.GetValue()
        assert "volume mesh" in help_text.casefold()
        assert "Docs: https://ansyshelp.ansys.com/auto-mesh" in help_text
    finally:
        dialog.Destroy()
        pane.Destroy()
        frame.Close()
        wx_session.Yield()


@pytest.mark.parametrize("journal_path", EXAMPLE_JOURNALS, ids=lambda p: p.name)
def test_example_journals_lint_clean(journal_path):
    assert journal_path.is_file()
    result = lint_file(journal_path)
    assert len(result.diagnostics) == 0, (
        f"Expected 0 diagnostics for {journal_path.name}, got: {result.diagnostics}"
    )
