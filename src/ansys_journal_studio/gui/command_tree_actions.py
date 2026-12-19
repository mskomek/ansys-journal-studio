"""Context actions and expansion state for the command tree."""

import json

import wx

from . import i18n


class CommandTreeActions:
    def bind_tree_actions(self):
        self._expanded = set()
        self._rendering = False
        self._searching = False
        self._state_restored = False
        self.tree.Bind(wx.EVT_TREE_ITEM_MENU, self._item_menu)
        self.tree.Bind(wx.EVT_RIGHT_UP, self._empty_menu)
        self.tree.Bind(wx.EVT_TREE_ITEM_EXPANDED, self._expansion_changed)
        self.tree.Bind(wx.EVT_TREE_ITEM_COLLAPSED, self._expansion_changed)

    def restore_tree_state(self, value):
        self._state_restored = False
        if value:
            try:
                keys = json.loads(value)
                if isinstance(keys, list) and all(
                    isinstance(key, list) and key and key[0] == "group" for key in keys
                ):
                    self._expanded = {tuple(key) for key in keys}
                    self._state_restored = True
            except (ValueError, TypeError):
                pass

    def tree_state(self):
        return json.dumps(sorted(self._expanded))

    def _expansion_changed(self, event):
        data = self.tree.GetItemData(event.GetItem())
        if not self._rendering and not self._searching and isinstance(data, tuple):
            if event.GetEventType() == wx.wxEVT_TREE_ITEM_EXPANDED:
                self._expanded.add(data)
            else:
                self._expanded.discard(data)
        event.Skip()

    def _item_menu(self, event):
        item = event.GetItem()
        if item.IsOk():
            self.tree.SelectItem(item)
        self._show_tree_menu(item if item.IsOk() else None)

    def _empty_menu(self, event):
        item, _flags = self.tree.HitTest(event.GetPosition())
        if not item.IsOk():
            self._show_tree_menu(None)
        else:
            event.Skip()

    def _show_tree_menu(self, item):
        menu = self.make_tree_menu(item)
        try:
            self.tree.PopupMenu(menu)
        finally:
            menu.Destroy()

    def make_tree_menu(self, item=None):
        menu = wx.Menu()

        def add(key, callback, enabled=True):
            entry = menu.Append(wx.ID_ANY, i18n.text(key))
            entry.Enable(enabled)
            menu.Bind(wx.EVT_MENU, lambda _event: callback(), id=entry.GetId())

        data = self.tree.GetItemData(item) if item and item.IsOk() else None
        branch = isinstance(data, tuple)
        command = isinstance(data, dict) and "command_path" in data
        add("tree.expand_all", self._expand_all)
        add("tree.collapse_all", self._collapse_all)
        menu.AppendSeparator()
        add("tree.expand_branch", lambda: self.tree.Expand(item), branch)
        add("tree.collapse_branch", lambda: self.tree.Collapse(item), branch)
        add("tree.copy", self._copy_command, command)
        add("button.insert", lambda: self._insert(None), command)
        add("tree.insert_edit", lambda: self._insert_edit(None), command)
        return menu

    def _collapse_all(self):
        self.tree.CollapseAll()
        if not self._searching:
            self._expanded.clear()

    def _expand_all(self):
        self.tree.ExpandAll()
        if not self._searching:
            self._expanded.update(key for key in self._nodes if key[0] == "group")

    def _copy_command(self):
        command = self.selected_command()
        if command and wx.TheClipboard.Open():
            try:
                wx.TheClipboard.SetData(wx.TextDataObject(str(command["command_path"])))
            finally:
                wx.TheClipboard.Close()
