import json

import pytest

wx = pytest.importorskip("wx")

from ansys_journal_studio.gui.command_pane import CommandBrowserPane  # noqa: E402


@pytest.fixture
def pane():
    app = wx.GetApp() or wx.App(False)
    frame = wx.Frame(None)
    panel = CommandBrowserPane(frame, lambda command: None)
    panel.set_commands([
        {"command_id": "a", "product_id": "fluent", "version_id": "25.2",
         "category": "Mesh", "command_path": "/mesh/example"},
        {"command_id": "b", "product_id": "fluent", "version_id": "25.2",
         "category": "File", "command_path": "/file/example"},
    ])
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
    for key, expected in [(None, (False, False)), (("group", "fluent"), (True, False)),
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
