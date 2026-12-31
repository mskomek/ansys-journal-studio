"""Targeted unit tests for ANSYS Journal Studio GUI UX fixes."""

from __future__ import annotations

from pathlib import Path

import pytest

wx = pytest.importorskip("wx")

from ansys_journal_studio.gui import i18n  # noqa: E402
from ansys_journal_studio.gui.command_edit_dialog import CommandEditDialog  # noqa: E402
from ansys_journal_studio.gui.frame import AnsysFrame, _template_document_name  # noqa: E402


def _make_frame(tmp_path):
    config = wx.FileConfig(
        "AnsysUxTests",
        "Tests",
        str(tmp_path / "ux_profile.ini"),
        "",
        wx.CONFIG_USE_LOCAL_FILE,
    )
    return AnsysFrame(config=config)


def _fire_combobox(control):
    event = wx.CommandEvent(wx.wxEVT_COMBOBOX, control.GetId())
    event.SetEventObject(control)
    event.SetString(control.GetValue())
    control.GetEventHandler().ProcessEvent(event)


def test_combobox_events_update_command_browser_and_respect_override(wx_session, tmp_path):
    frame = _make_frame(tmp_path)
    try:
        frame.product_choice.SetStringSelection("MAPDL")
        _fire_combobox(frame.product_choice)
        assert frame.command_pane._context == ("mechanical-apdl", "25.2")

        frame.version_choice.SetStringSelection("26.1")
        _fire_combobox(frame.version_choice)
        assert frame.command_pane._context == ("mechanical-apdl", "26.1")

        # Opening a Fluent document syncs product_choice and command_pane context.
        fluent_editor = frame.new_document("/solve/iterate 10\n", "case.jou")
        assert fluent_editor.dialect == "fluent"
        assert frame.product_choice.GetValue() == "Fluent"
        assert frame.command_pane._context == ("fluent", "26.1")

        # Manual override on product_choice is preserved across _update_context for the same editor.
        frame.product_choice.SetStringSelection("Workbench")
        _fire_combobox(frame.product_choice)
        assert frame.command_pane._context == ("workbench", "26.1")
        frame._update_context(fluent_editor)
        assert frame.product_choice.GetValue() == "Workbench"
        assert frame.command_pane._context == ("workbench", "26.1")

        # Changing dialect_choice syncs product_choice and command_pane context.
        frame.dialect_choice.SetStringSelection("mapdl")
        _fire_combobox(frame.dialect_choice)
        assert fluent_editor.dialect == "mapdl"
        assert frame.product_choice.GetValue() == "MAPDL"
        assert frame.command_pane._context == ("mechanical-apdl", "26.1")
    finally:
        for editor in frame._editors():
            editor.SetSavePoint()
        frame.Close()
        wx_session.Yield()


@pytest.mark.parametrize(
    ("template_name", "expected_name", "expected_dialect", "expected_product", "expected_product_id"),
    [
        ("fluent-2025r2-solution-tui.jou.tpl", "Untitled-fluent-2025r2-solution-tui.jou", "fluent", "Fluent", "fluent"),
        ("mapdl-2025r2-static-structural.mac.tpl", "Untitled-mapdl-2025r2-static-structural.mac", "mapdl", "MAPDL", "mechanical-apdl"),
        ("workbench-2025r2-fluid-study.wbjn.tpl", "Untitled-workbench-2025r2-fluid-study.wbjn", "workbench", "Workbench", "workbench"),
        ("cfd-post-2025r2-summary.cse.tpl", "Untitled-cfd-post-2025r2-summary.cse", "cfd-post-session", "CFD-Post", "cfd-post"),
    ],
)
def test_new_from_template_preserves_extension_and_syncs_dialect(
    wx_session,
    monkeypatch,
    tmp_path,
    template_name,
    expected_name,
    expected_dialect,
    expected_product,
    expected_product_id,
):
    templates_dir = Path(__file__).resolve().parents[1] / "src" / "ansys_journal_studio" / "templates"
    template_path = templates_dir / template_name
    content = template_path.read_text(encoding="utf-8")

    class FakeGalleryDialog:
        def __init__(self, _parent, _templates):
            pass

        def ShowModal(self):
            return wx.ID_OK

        def selected_template(self):
            return template_path, content

        def Destroy(self):
            pass

    frame = _make_frame(tmp_path)
    monkeypatch.setattr("ansys_journal_studio.gui.frame.TemplateGalleryDialog", FakeGalleryDialog)
    try:
        assert _template_document_name(Path("plain.tpl")) == "Untitled-plain.jou"
        frame.new_from_template()
        editor = frame._active_editor()
        assert editor is not None
        assert editor.document_name == expected_name
        assert not editor.document_name.endswith(".jou.jou")
        assert editor.dialect == expected_dialect
        assert frame.product_choice.GetValue() == expected_product
        assert frame.command_pane._context[0] == expected_product_id
    finally:
        for editor in frame._editors():
            editor.SetSavePoint()
        frame.Close()
        wx_session.Yield()


def test_commands_pane_uses_separate_dock_layer_and_keeps_height_at_1280x720(wx_session, tmp_path):
    frame = _make_frame(tmp_path)
    try:
        frame.SetSize(wx.Size(1280, 720))
        frame.Show()
        frame.toggle_pane("project", True)
        frame.toggle_pane("commands", True)
        frame.Layout()
        wx_session.Yield()

        project_pane = frame._aui.GetPane("project")
        commands_pane = frame._aui.GetPane("commands")
        assert project_pane.dock_layer == 0
        assert commands_pane.dock_layer == 1
        assert commands_pane.dock_layer != project_pane.dock_layer
        assert frame.command_pane.GetSize().height >= 300
        assert frame.command_pane.tree.GetSize().height > 100
    finally:
        frame.Close()
        wx_session.Yield()


def test_command_edit_dialog_cancel_and_status_bar_localization(wx_session, tmp_path):
    command = {
        "command_id": "fixture.cancel",
        "product_id": "fluent",
        "version_id": "25.2",
        "mode_scope": "solution",
        "language": "tui",
        "command_path": "/solve/iterate",
        "kind": "executable",
        "parameter_status": "complete",
        "verification_status": "documented",
        "parameters": [],
        "prompts": [],
        "sources": [{"source_id": "test", "url": "https://example.org", "release": "test"}],
        "field_evidence": [],
    }
    frame = _make_frame(tmp_path)
    try:
        for lang, expected_cancel in (("en", "Cancel"), ("tr", "İptal")):
            frame.set_language(lang)
            dialog = CommandEditDialog(frame, command)
            try:
                assert dialog.cancel_button.GetLabel() == expected_cancel
                assert dialog.FindWindow(wx.ID_CANCEL).GetLabel() == expected_cancel
            finally:
                dialog.Destroy()
            status_bar = frame.GetStatusBar()
            assert status_bar.GetStatusText(0) == i18n.text("status.ready")
            assert status_bar.GetStatusText(2) == i18n.text("status.cursor").format(line=1, column=1)
            assert status_bar.GetStatusText(3) == i18n.text("status.summary").format(
                errors=0, warnings=0, info=0
            )
    finally:
        frame.set_language("en")
        frame.Close()
        wx_session.Yield()


def test_toolbar_labeled_buttons_and_language_updates(wx_session, tmp_path):
    frame = _make_frame(tmp_path)
    try:
        assert isinstance(frame.lint_button, wx.Button)
        assert isinstance(frame.template_button, wx.Button)
        assert isinstance(frame.commands_button, wx.Button)

        frame.set_language("en")
        assert frame.lint_button.GetLabel() == "Lint"
        assert frame.template_button.GetLabel() == "Templates"
        assert frame.commands_button.GetLabel() == "Commands"
        assert frame.template_button.GetToolTipText() == i18n.catalog("en")["action.new_template"]
        assert frame.commands_button.GetToolTipText() == i18n.catalog("en")["action.commands"]

        frame.set_language("tr")
        assert frame.lint_button.GetLabel() == "Lint"
        assert frame.template_button.GetLabel() == "Şablonlar"
        assert frame.commands_button.GetLabel() == "Komutlar"
        assert frame.template_button.GetToolTipText() == i18n.catalog("tr")["action.new_template"]
        assert frame.commands_button.GetToolTipText() == i18n.catalog("tr")["action.commands"]
    finally:
        frame.set_language("en")
        frame.Close()
        wx_session.Yield()
