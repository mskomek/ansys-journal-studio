import json

import pytest

wx = pytest.importorskip("wx")

from ansys_journal_studio.gui.command_pane import CommandBrowserPane  # noqa: E402


@pytest.fixture
def pane(wx_session):
    app = wx_session
    frame = wx.Frame(None)
    panel = CommandBrowserPane(frame, lambda command: None)
    panel.set_commands([
        {"command_id": "a", "product_id": "fluent", "version_id": "25.2",
         "category": "Mesh", "command_path": "/mesh/example"},
        {"command_id": "b", "product_id": "fluent", "version_id": "25.2",
         "category": "File", "command_path": "/file/example"},
    ])
    panel.set_view("tree")
    yield panel
    frame.Destroy()
    app.Yield()


def test_search_restores_expansion_and_selection(pane):
    pane._expand_all()
    original = pane.tree_state()
    pane.tree.SelectItem(pane._nodes[("command", "a")])
    pane.search.ChangeValue("file")
    pane._filter()
    assert pane._shown == 1
    assert pane.tree_state() == original
    pane.search.ChangeValue("")
    pane._filter()
    assert pane.selected_command()["command_id"] == "a"
    assert pane.tree_state() == original
    pane._collapse_all()
    assert json.loads(pane.tree_state()) == []
    pane.restore_tree_state("[]")
    pane.set_commands(pane._commands)
    assert json.loads(pane.tree_state()) == []


def test_context_actions_depend_on_node_type(pane):
    for key, expected in [(None, (False, False)),
                          (("group", "tree", "fluent", "25.2", "", "mesh"), (True, False)),
                          (("command", "a"), (False, True))]:
        menu = pane.make_tree_menu(pane._nodes.get(key))
        entries = [entry for entry in menu.GetMenuItems() if not entry.IsSeparator()]
        assert entries[0].IsEnabled() and entries[1].IsEnabled()
        assert entries[2].IsEnabled() == expected[0]
        assert entries[4].IsEnabled() == expected[1]
        assert entries[5].IsEnabled() == expected[1]
        assert entries[6].IsEnabled() == expected[1]
        menu.Destroy()


def test_context_selects_clicked_item(pane, monkeypatch):
    first = pane._nodes[("command", "a")]
    second = pane._nodes[("command", "b")]
    pane.tree.SelectItem(first)
    seen = []
    monkeypatch.setattr(pane, "_show_tree_menu", lambda item: seen.append(
        pane.selected_command()["command_id"]))

    class Event:
        def GetItem(self):
            return second

    pane._item_menu(Event())
    assert seen == ["b"]


def test_views_and_context_filter(pane):
    for view in ("workflow", "tree", "az"):
        pane.set_view(view)
        pane.set_context("fluent", "25.2")
        assert pane._total == 2
        pane.set_context("mechanical-apdl", "25.2")
        assert pane._total == 0
    pane.set_context("fluent", "25.2")
    pane.mode_choice.SetSelection(2)
    pane._mode_changed(None)
    assert pane._total == 0


def test_native_keyboard_focus_traversal_and_tree_key_delivery(pane):
    from ansys_journal_studio.gui import i18n

    previous_language = i18n.language()
    try:
        i18n.set_language("en")
        pane.set_language()
        pane.set_commands([
            {"command_id": "first", "product_id": "fluent", "version_id": "25.2",
             "category": "Same", "command_path": "/same/first"},
            {"command_id": "second", "product_id": "fluent", "version_id": "25.2",
             "category": "Same", "command_path": "/same/second"},
        ])
        pane.set_view("tree")
        pane._expand_all()
        frame = pane.GetParent()
        frame.Show()
        frame.Raise()
        pane.Layout()
        wx.Yield()

        assert pane.search.GetName() == i18n.text("field.command_search")
        assert pane.tree.GetName() == i18n.text("access.command_browser")
        pane.search.SetFocus()
        wx.Yield()
        assert wx.Window.FindFocus() is pane.search

        assert pane.search.Navigate(wx.NavigationKeyEvent.IsForward)
        wx.Yield()
        assert wx.Window.FindFocus() is pane.tree
        assert pane.tree.Navigate(wx.NavigationKeyEvent.IsBackward)
        wx.Yield()
        assert wx.Window.FindFocus() is pane.search

        keycodes = []
        pane.tree.Bind(wx.EVT_KEY_DOWN, lambda event: keycodes.append(event.GetKeyCode()))
        pane.tree.SetFocus()
        event = wx.KeyEvent(wx.EVT_KEY_DOWN.typeId)
        event.SetKeyCode(wx.WXK_DOWN)
        assert pane.tree.GetEventHandler().ProcessEvent(event)
        assert keycodes == [wx.WXK_DOWN]
    finally:
        i18n.set_language(previous_language)
        pane.set_language()


@pytest.mark.parametrize("size", [10_000, 50_000])
def test_large_catalog_is_searchable_and_paged(pane, size):
    pane.set_commands([
        {"command_id": str(i), "product_id": "fixture", "version_id": "1",
         "command_path": f"/example/item-{i:05d}"} for i in range(size)
    ])
    assert pane._total == size
    assert pane._shown == pane.PAGE_SIZE
    pane._change_page(1)
    assert pane._page == 1
    pane.search.ChangeValue(f"/example/item-{size - 1:05d}")
    pane._filter()
    assert pane._total == 1
    pane.search.ChangeValue("")
    pane._filter()
    assert pane._page == 1
