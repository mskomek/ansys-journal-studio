"""Focused tests for Command Browser ergonomic improvements."""

import pytest

wx = pytest.importorskip("wx")

from ansys_journal_studio.gui import i18n  # noqa: E402
from ansys_journal_studio.gui.browser_views import is_command_ready  # noqa: E402
from ansys_journal_studio.gui.command_pane import CommandBrowserPane  # noqa: E402


SAMPLE_COMMANDS = [
    {
        "command_id": "complete-cmd",
        "product_id": "fluent",
        "version_id": "25.2",
        "mode_scope": "solution",
        "command_path": "/solve/iterate",
        "parameter_status": "complete",
    },
    {
        "command_id": "inline-cmd",
        "product_id": "fluent",
        "version_id": "25.2",
        "mode_scope": "solution",
        "command_path": "/file/read-case",
        "parameter_status": "partial",
        "extensions": {"tui_inline_form": "example"},
    },
    {
        "command_id": "subset-cmd",
        "product_id": "mechanical-apdl",
        "version_id": "25.2",
        "mode_scope": "unknown",
        "command_path": "SOLVE",
        "parameter_status": "partial",
        "extensions": {"documented_subset": True},
    },
    {
        "command_id": "unverified-cmd",
        "product_id": "fluent",
        "version_id": "25.2",
        "mode_scope": "solution",
        "command_path": "/mesh/unknown-cmd",
        "parameter_status": "unknown",
    },
]


@pytest.fixture
def pane(wx_session):
    frame = wx.Frame(None)
    panel = CommandBrowserPane(frame, lambda *_args, **_kwargs: None)
    panel.set_commands(SAMPLE_COMMANDS)
    yield panel
    frame.Destroy()
    wx_session.Yield()


def test_is_command_ready_classification():
    assert is_command_ready({"parameter_status": "complete"}) is True
    assert is_command_ready({"parameter_status": "partial",
                             "extensions": {"tui_inline_form": "example"}}) is True
    assert is_command_ready({"parameter_status": "unknown",
                             "extensions": {"documented_subset": True}}) is True
    assert is_command_ready({"parameter_status": "partial",
                             "extensions": {"tui_inline_form": "other"}}) is False
    assert is_command_ready({"parameter_status": "unknown"}) is False
    assert is_command_ready({}) is False


def test_ready_only_filter_across_views_and_count_label(pane):
    assert pane.ready_only.GetValue() is False
    assert pane._total == 4
    assert "4" in pane.count.GetLabel()

    pane.ready_only.SetValue(True)
    for view in ("workflow", "tree", "az"):
        pane.set_view(view)
        assert pane._total == 3
        assert pane._shown == 3
        visible_ids = {key[1] for key in pane._nodes if key[0] == "command"}
        assert visible_ids == {"complete-cmd", "inline-cmd", "subset-cmd"}
        assert pane.count.GetLabel() == i18n.text("tree.count").format(
            shown=3, start=1, end=3, total=3
        )

    pane.ready_only.SetValue(False)
    pane._filter()
    assert pane._total == 4


def test_search_cancel_button_clears_and_refilters(pane):
    assert pane.search.IsCancelButtonVisible() is True
    pane.search.ChangeValue("iterate")
    pane._filter()
    assert pane._total == 1

    event = wx.CommandEvent(wx.wxEVT_SEARCHCTRL_CANCEL_BTN, pane.search.GetId())
    pane.search.GetEventHandler().ProcessEvent(event)
    assert pane.search.GetValue() == ""
    assert pane._total == 4


def test_ready_only_language_refresh_and_horizontal_action_row(pane):
    previous_language = i18n.language()
    try:
        for language in ("en", "tr"):
            i18n.set_language(language)
            pane.set_language()
            expected = i18n.text("view.ready_only")
            assert pane.ready_only.GetLabel() == expected
            assert pane.ready_only.GetName() == expected
            assert expected != "view.ready_only"
    finally:
        i18n.set_language(previous_language)
        pane.set_language()

    action_sizer = pane.insert_button.GetContainingSizer()
    assert action_sizer is not None
    assert action_sizer is pane.edit_button.GetContainingSizer()
    assert action_sizer.GetOrientation() == wx.HORIZONTAL
