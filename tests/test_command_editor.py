import pytest

wx = pytest.importorskip("wx")

from ansys_journal_studio.gui.command_edit_dialog import CommandEditDialog  # noqa: E402
from ansys_journal_studio.gui.command_edit_model import draft_comment, parse_input  # noqa: E402
from ansys_journal_studio.gui.command_insertion import insert_text  # noqa: E402
from ansys_journal_studio.gui.frame import AnsysFrame  # noqa: E402


def synthetic_record():
    fields = ["command_path", "kind", "parameter_status", "prompts", "parameters.n.type",
              "parameters.n.default"]
    return {
        "command_id": "fixture", "product_id": "fluent", "version_id": "25.2",
        "mode_scope": "test", "language": "tui", "command_path": "/example",
        "kind": "executable", "parameter_status": "complete", "verification_status": "documented",
        "parameters": [{"name": "n", "type": "integer", "required": True,
                        "default": {"kind": "literal", "value": 0}}],
        "prompts": [{"id": "n", "parameter": "n"}], "prompt_start": "n",
        "sources": [{"source_id": "test", "url": "https://example.org", "release": "test"}],
        "field_evidence": [{"field": field, "source_id": "test", "level": "documented",
                            "locator": "synthetic fixture"} for field in fields],
    }


def test_preview_and_single_undo():
    app = wx.GetApp() or wx.App(False)
    frame = AnsysFrame()
    editor = frame.new_document()
    dialog = CommandEditDialog(frame, synthetic_record())
    try:
        assert dialog.preview.GetValue() == "/example 0\n"
        _parameter, _panel, use, control, _choices = dialog.fields["n"]
        use.SetValue(True)
        control.ChangeValue("3")
        dialog._refresh()
        assert dialog.preview.GetValue() == "/example 3\n"
        control.ChangeValue("bad")
        dialog._refresh()
        assert not dialog.insert.IsEnabled()
        insert_text(editor, "/example 3\n")
        assert editor.GetText() == "/example 3\n"
        editor.Undo()
        assert editor.GetText() == ""
    finally:
        dialog.Destroy()
        editor.SetSavePoint()
        frame.Close()
        app.Yield()


def test_unverified_draft_and_input_conversion():
    assert draft_comment({"language": "tui", "command_path": "/example"}) == (
        "; Unverified command: /example\n"
    )
    assert draft_comment({"language": "tui", "command_path": "/a\n/exit"}) is None
    assert parse_input({"type": "vector"}, "[1, 2]") == [1, 2]
    with pytest.raises(ValueError):
        parse_input({"type": "integer"}, "1.5")
