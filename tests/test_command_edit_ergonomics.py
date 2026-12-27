"""Focused tests for CommandEditDialog and command_edit_model ergonomics."""

import pytest

from ansys_journal_studio.core.commands.render import RenderResult
from ansys_journal_studio.gui import i18n
from ansys_journal_studio.gui.command_edit_model import (
    command_summary,
    format_parameter_hint,
    format_status_summary,
    parameter_placeholder,
)


def _synthetic_command(*, summary="", with_default_evidence=True):
    fields = ["command_path", "kind", "parameter_status", "prompts", "parameters.n.type"]
    if with_default_evidence:
        fields.append("parameters.n.default")
    command = {
        "command_id": "fixture.ergonomics",
        "product_id": "fluent",
        "version_id": "25.2",
        "mode_scope": "test",
        "language": "tui",
        "command_path": "/solve/example",
        "kind": "executable",
        "parameter_status": "complete",
        "verification_status": "documented",
        "parameters": [
            {
                "name": "n",
                "type": "integer",
                "required": True,
                "units": "steps",
                "description": "Iteration count",
                "default": {"kind": "literal", "value": 5},
            }
        ],
        "prompts": [{"id": "n", "parameter": "n"}],
        "prompt_start": "n",
        "sources": [{"source_id": "test", "url": "https://example.org", "release": "test"}],
        "field_evidence": [
            {"field": field, "source_id": "test", "level": "documented", "locator": "fixture"}
            for field in fields
        ],
    }
    if summary:
        command["legacy"] = {"summary": summary}
    return command


def test_format_parameter_hint_omits_empty_units_and_respects_evidence():
    i18n.set_language("en")
    required_param = {
        "name": "vel",
        "type": "vector",
        "required": True,
        "units": "",
        "default": {"kind": "required"},
    }
    hint = format_parameter_hint(required_param, i18n.text)
    assert hint == "Required · Vector"
    assert not hint.endswith("· ")

    cmd_evidenced = _synthetic_command(with_default_evidence=True)
    param = cmd_evidenced["parameters"][0]
    hint_evidenced = format_parameter_hint(param, i18n.text, command=cmd_evidenced)
    assert hint_evidenced == "Optional · Integer · steps · Default: 5 · Iteration count"

    cmd_unevidenced = _synthetic_command(with_default_evidence=False)
    hint_unevidenced = format_parameter_hint(param, i18n.text, command=cmd_unevidenced)
    assert hint_unevidenced == "Required · Integer · steps · Iteration count"
    assert "Default:" not in hint_unevidenced

    i18n.set_language("tr")
    try:
        hint_tr = format_parameter_hint(param, i18n.text, command=cmd_evidenced)
        assert "İsteğe bağlı" in hint_tr
        assert "Tam sayı" in hint_tr
        assert "Varsayılan: 5" in hint_tr
    finally:
        i18n.set_language("en")


def test_parameter_placeholder_and_summary_helpers():
    i18n.set_language("en")
    assert parameter_placeholder({"name": "a", "type": "integer", "default": {"kind": "required"}}, i18n.text) == "e.g. 10"
    assert parameter_placeholder({"name": "b", "type": "decimal", "default": {"kind": "none"}}, i18n.text) == "e.g. 0.5"
    assert parameter_placeholder({"name": "v", "type": "vector", "default": {"kind": "required"}}, i18n.text) == "[0, 0, 1]"
    assert parameter_placeholder({"name": "l", "type": "list", "default": {"kind": "required"}}, i18n.text) == "[0, 0, 1]"

    cmd_evidenced = _synthetic_command(with_default_evidence=True)
    assert parameter_placeholder(cmd_evidenced["parameters"][0], i18n.text, command=cmd_evidenced) == "5"
    cmd_unevidenced = _synthetic_command(with_default_evidence=False)
    assert parameter_placeholder(cmd_unevidenced["parameters"][0], i18n.text, command=cmd_unevidenced) == "e.g. 10"

    assert command_summary({"summary": "  Run solver  "}) == "Run solver"
    assert command_summary({"legacy": {"summary": "Legacy summary"}}) == "Legacy summary"
    assert command_summary({}) == ""


def test_format_status_summary_and_locale_parity():
    i18n.set_language("en")
    assert format_status_summary(RenderResult(text="/ok\n"), {}, i18n.text) == "Ready to insert"
    assert format_status_summary(RenderResult(text="/ok\n", warnings=("note",)), {}, i18n.text) == "Ready with 1 note(s)"
    err_summary = format_status_summary(RenderResult(errors=("missing value",)), {"n": "bad int"}, i18n.text)
    assert "2 issue(s) to resolve" in err_summary
    assert "n: bad int" in err_summary

    assert set(i18n.catalog("en")) == set(i18n.catalog("tr"))


def test_dialog_ergonomics_header_monospace_reset_and_copy(wx_session):
    wx = pytest.importorskip("wx")
    from ansys_journal_studio.gui.command_edit_dialog import CommandEditDialog
    from ansys_journal_studio.gui.frame import AnsysFrame

    i18n.set_language("en")
    frame = AnsysFrame()
    dialog = CommandEditDialog(frame, _synthetic_command(summary="Run a synthetic iteration command."))
    try:
        assert dialog.header_label.GetLabel() == "/solve/example"
        assert dialog.header_label.GetFont().GetWeight() == wx.FONTWEIGHT_BOLD
        assert dialog.language_badge is not None
        assert dialog.language_badge.GetLabel() == "[tui]"
        assert dialog.summary_label is not None
        assert "synthetic iteration" in dialog.summary_label.GetLabel()
        assert dialog.preview.GetFont().IsFixedWidth()
        assert dialog.preview.GetFont().GetFamily() in (wx.FONTFAMILY_TELETYPE, wx.FONTFAMILY_MODERN)
        assert dialog.GetDefaultItem() == dialog.insert
        assert dialog.preview.GetValue() == "/solve/example 5\n"
        expected_ready = (
            i18n.text("edit.status_ready_warnings").format(count=len(dialog._result.warnings))
            if dialog._result.warnings
            else i18n.text("edit.status_ready")
        )
        assert dialog.status_label.GetLabel() == expected_ready
        assert dialog.insert.IsEnabled()
        assert dialog.copy_button.IsEnabled()

        _parameter, _panel, use, control, _choices = dialog.fields["n"]
        use.SetValue(True)
        control.ChangeValue("bad")
        dialog._refresh()
        assert not dialog.insert.IsEnabled()
        assert not dialog.copy_button.IsEnabled()
        assert "n:" in dialog.preview.GetValue()
        assert "n:" in dialog.status_label.GetLabel()

        dialog._reset()
        assert not use.GetValue()
        assert control.GetValue() == "5"
        assert dialog.insert.IsEnabled()
        assert dialog.copy_button.IsEnabled()
        assert dialog.preview.GetValue() == "/solve/example 5\n"
        assert dialog.status_label.GetLabel() == expected_ready

        if dialog._copy_preview():
            assert dialog.status_label.GetLabel() == i18n.text("edit.status_copied")
    finally:
        dialog.Destroy()
        frame.Close()
        wx_session.Yield()
