from __future__ import annotations

from pathlib import Path

import pytest

wx = pytest.importorskip("wx")

from ansys_journal_studio.gui import i18n  # noqa: E402
from ansys_journal_studio.gui.editor import stc  # noqa: E402
from ansys_journal_studio.gui.frame import AnsysFrame  # noqa: E402
from ansys_journal_studio.gui.editor import INDICATORS, MARKERS  # noqa: E402
from ansys_journal_studio.gui.preferences import read_preferences, write_preferences  # noqa: E402


@pytest.fixture(scope="module")
def wx_app():
    app = wx.App(False)
    yield app
    app.ExitMainLoop()


def test_command_browser_loads_when_reopened(wx_app, monkeypatch):
    frame = AnsysFrame()
    calls = []
    monkeypatch.setattr(frame, "_ensure_command_catalog", lambda: calls.append(True))
    frame.toggle_pane("commands", False)
    frame.toggle_pane("commands", True)
    assert calls == [True]
    frame.toggle_pane("commands", False)
    frame._load_visible_command_browser()
    assert calls == [True]
    frame.toggle_pane("commands", True)
    frame._load_visible_command_browser()
    assert calls == [True, True, True]
    frame.Close()
    wx_app.Yield()


def test_frame_open_lint_localize_close(wx_app):
    fixture = Path(__file__).parent / "fixtures" / "fluent_missing_version.jou"
    frame = AnsysFrame()
    frame.Show()
    wx_app.Yield()
    frame.open_file(fixture)
    assert frame.notebook.GetPageCount() == 1
    diagnostics = frame.run_lint_sync()
    assert diagnostics
    assert frame.diagnostics.list.GetItemCount() > 0
    assert frame.diagnostics.list.GetItem(0).GetImage() >= 0
    assert frame.GetStatusBar().GetFieldsCount() == 4
    assert frame.GetStatusBar().GetStatusText(3) == i18n.text("status.summary").format(
        errors=0, warnings=1, info=1)
    assert frame._aui.GetPane("commands").IsOk()
    assert frame.center_book.GetSelection() == 1
    editor = frame._active_editor()
    system_text = wx.SystemSettings.GetColour(wx.SYS_COLOUR_WINDOWTEXT)
    assert editor.StyleGetForeground(stc.STC_LISP_KEYWORD) != system_text
    frame.set_language("tr")
    assert frame.GetTitle() == i18n.catalog("tr")["app.title"]
    assert frame.diagnostics.filter_label.GetLabel() == i18n.catalog("tr")["label.filter"]
    assert frame.dialect_label.GetLabel() == i18n.catalog("tr")["label.dialect"]
    assert frame.version_label.GetLabel() == i18n.catalog("tr")["label.version"]
    assert frame.product_label.GetLabel() == i18n.catalog("tr")["label.product"]
    assert frame.dialect_choice.GetValue() == i18n.catalog("tr")["choice.auto"]
    frame.set_language("en")
    frame.Close()
    wx_app.Yield()


def test_markers_details_welcome_command_pane_and_preferences(wx_app, tmp_path):
    frame = AnsysFrame()
    frame.Show()
    wx_app.Yield()
    assert frame.center_book.GetSelection() == 0
    frame.open_file(Path(__file__).parent / "fixtures" / "fluent_missing_version.jou")
    editor = frame._active_editor()
    editor.SetText("(alpha)\n" * 10000)
    editor.mark_diagnostic(1, severity="error", message="syntax error")
    editor.mark_diagnostic(2, severity="warning", message="check version")
    editor.mark_diagnostic(3, severity="info", message="informational")
    assert len(set(MARKERS.values())) == len(set(INDICATORS.values())) == 3
    expected_shapes = {"error": stc.STC_MARK_CIRCLE,
                       "warning": stc.STC_MARK_SHORTARROW,
                       "info": stc.STC_MARK_SMALLRECT}
    for line, severity in enumerate(("error", "warning", "info")):
        assert editor.MarkerGet(line) & (1 << MARKERS[severity])
        assert editor._messages[line]
        assert editor.GetMarkerSymbolDefined(MARKERS[severity]) == expected_shapes[severity]
        assert editor.IndicatorGetStyle(INDICATORS[severity]) == stc.STC_INDIC_SQUIGGLE
    indicator_colours = {editor.IndicatorGetForeground(value).Get() for value in INDICATORS.values()}
    assert len(indicator_colours) == 3
    assert editor.GetMarginWidth(0) > editor.FromDIP(48)
    diagnostics = frame.run_lint_sync()
    assert diagnostics
    first = diagnostics[0]
    frame._on_diagnostic(first)
    assert frame.details.card.IsShown()
    assert not frame.details.docs_button.IsEnabled() or bool(getattr(first, "source_url", ""))
    frame.details.show_summary(frame.diagnostics.counts(), "Fluent · 25.2")
    assert frame.details.placeholder.IsShown()
    assert "select" in frame.details.placeholder.GetLabel().casefold()
    frame._commands_loaded([{"product_id": "fluent", "version_id": "25.2",
                             "category": "Mesh", "command_path": "/mesh/scale",
                             "verification_status": "verified", "parameters": ["factor"]}])
    assert frame._aui.GetPane("commands").IsShown()
    root = frame.command_pane.tree.GetRootItem()
    product, cookie = frame.command_pane.tree.GetFirstChild(root)
    version, cookie = frame.command_pane.tree.GetFirstChild(product)
    category, cookie = frame.command_pane.tree.GetFirstChild(version)
    command, cookie = frame.command_pane.tree.GetFirstChild(category)
    frame.command_pane.tree.SelectItem(command)
    frame.command_pane._select(None)
    assert "/mesh/scale" in frame.command_pane.help.GetValue()
    editor.SetSavePoint()
    frame.Close()
    wx_app.Yield()


def test_preferences_file_config_round_trip(wx_app, tmp_path):
    path = str(tmp_path / "studio.ini")
    config = wx.FileConfig("StudioTests", "Codex", path, "", wx.CONFIG_USE_LOCAL_FILE)
    expected = {"theme": "dark", "font_size": 16, "auto_lint": True, "debounce_ms": 1200}
    write_preferences(config, expected)
    config.Flush()
    restored = wx.FileConfig("StudioTests", "Codex", path, "", wx.CONFIG_USE_LOCAL_FILE)
    assert read_preferences(restored) == expected
