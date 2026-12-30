"""Coordinate command preview and insertion into the active document."""

try:
    import wx
    from .command_edit_dialog import CommandEditDialog
except ModuleNotFoundError:  # pragma: no cover - headless core tests without wx
    wx = None
    CommandEditDialog = None

from ansys_journal_studio.core.commands.migration import migrate_registry
from ansys_journal_studio.core.commands.render import render_command
from . import i18n


def insert_command(frame, record, edit=False):
    command = record if "kind" in record else migrate_registry(
        {"schema_version": 1, "commands": [record]}
    )["commands"][0]
    if frame.version_choice.GetValue() != command.get("version_id"):
        wx.MessageBox(i18n.text("edit.context_mismatch"), i18n.text("button.insert"),
                      wx.OK | wx.ICON_WARNING, frame)
        return
    expected = _document_dialect(command)
    if not expected:
        wx.MessageBox(i18n.text("edit.context_mismatch"), i18n.text("button.insert"),
                      wx.OK | wx.ICON_WARNING, frame)
        return
    result = render_command(command)
    if edit or not result.ready or command.get("parameter_status") == "partial":
        with CommandEditDialog(frame, command) as dialog:
            if dialog.ShowModal() != wx.ID_OK:
                return
            text = dialog.result_text
    else:
        text = result.text
    if not text:
        return
    editor = frame._active_editor()
    if not editor:
        answer = wx.MessageBox(i18n.text("edit.new_document"), i18n.text("action.new"),
                               wx.YES_NO | wx.NO_DEFAULT | wx.ICON_QUESTION, frame)
        if answer != wx.YES:
            return
        editor = frame.new_document(dialect_override=expected)
    compatible_cfx = expected == "cfx-pre-session" and editor.dialect == "ccl"
    if editor.dialect != expected and not compatible_cfx:
        wx.MessageBox(i18n.text("edit.context_mismatch"), i18n.text("button.insert"),
                      wx.OK | wx.ICON_WARNING, frame)
        return
    insert_text(editor, text)


def _document_dialect(command):
    language = command["language"]
    if language == "aqwa-record" and command["product_id"] == "aqwa":
        return "aqwa-input"
    if language == "ccl" and command["product_id"] == "cfx":
        return "cfx-pre-session"
    if language == "cfd-post" and command["product_id"] == "cfd-post":
        return "cfd-post-session"
    if language == "icem-tcl" and command["product_id"] == "icem":
        return "icem-replay-tcl"
    if language == "turbo-grid-ccl" and command["product_id"] == "turbo-grid":
        return "turbo-grid-session"
    if language == "system-coupling" and command["product_id"] == "system-coupling":
        return "sysc-python"
    if language == "tui":
        return "fluent" if command["product_id"] == "fluent" else ""
    if language == "apdl":
        return "mapdl" if command["product_id"] in ("mapdl", "mechanical-apdl") else ""
    if language == "scheme" and command["product_id"] == "fluent":
        return "fluent"
    if language == "python":
        return {"mechanical": "mechanical-python", "workbench": "workbench", "aedt": "aedt-python"}.get(
            command["product_id"], ""
        )
    return ""


def insert_text(editor, text):
    """Replace the selection as one undo action, preserving surrounding lines."""
    start = editor.GetSelectionStart()
    if start and editor.GetTextRange(start - 1, start) not in ("\n", "\r"):
        text = "\n" + text
    editor.BeginUndoAction()
    try:
        editor.ReplaceSelection(text)
    finally:
        editor.EndUndoAction()
    editor.SetFocus()
