"""Searchable command tree grouped by product, release, and category."""

from __future__ import annotations

import wx

from . import i18n


class CommandBrowserPane(wx.Panel):
    def __init__(self, parent, on_insert):
        super().__init__(parent)
        self._on_insert = on_insert
        self._commands = []
        self.search = wx.SearchCtrl(self)
        self.search.SetDescriptiveText(i18n.text("field.command_search"))
        self.search.SetName(i18n.text("field.command_search"))
        self.tree = wx.TreeCtrl(self, style=wx.TR_HAS_BUTTONS | wx.TR_LINES_AT_ROOT |
                                wx.TR_HIDE_ROOT)
        self.tree.SetName(i18n.text("access.command_browser"))
        self.help = wx.TextCtrl(self, style=wx.TE_MULTILINE | wx.TE_READONLY)
        self.insert_button = wx.Button(self, label=i18n.text("button.insert"))
        root = wx.BoxSizer(wx.VERTICAL)
        root.Add(self.search, 0, wx.EXPAND | wx.ALL, self.FromDIP(6))
        root.Add(self.tree, 2, wx.EXPAND | wx.LEFT | wx.RIGHT, self.FromDIP(6))
        root.Add(self.help, 1, wx.EXPAND | wx.ALL, self.FromDIP(6))
        root.Add(self.insert_button, 0, wx.ALIGN_RIGHT | wx.ALL, self.FromDIP(6))
        self.SetSizer(root)
        self.search.Bind(wx.EVT_TEXT, self._filter)
        self.tree.Bind(wx.EVT_TREE_SEL_CHANGED, self._select)
        self.tree.Bind(wx.EVT_TREE_ITEM_ACTIVATED, self._insert)
        self.insert_button.Bind(wx.EVT_BUTTON, self._insert)
        self.set_language()

    def set_commands(self, commands):
        self._commands = list(commands)
        self._filter()

    def set_language(self):
        self.search.SetName(i18n.text("field.command_search"))
        self.search.SetDescriptiveText(i18n.text("field.command_search"))
        self.tree.SetName(i18n.text("access.command_browser"))
        self.insert_button.SetLabel(i18n.text("button.insert"))

    def _filter(self, _event=None):
        query = self.search.GetValue().casefold()
        items = [item for item in self._commands
                 if not query or query in str(item.get("command_path", "")).casefold()
                 or query in str(item.get("category", "")).casefold()]
        self.tree.DeleteAllItems()
        root = self.tree.AddRoot("commands")
        groups = {}

        def group(key, label, parent):
            if key not in groups:
                groups[key] = self.tree.AppendItem(parent, label)
            return groups[key]

        for command in items[:5000]:
            product = str(command.get("product_id", "unknown"))
            version = str(command.get("version_id", "unknown"))
            category = str(command.get("category", "Other"))
            path = str(command.get("command_path", ""))
            group(product, product, root)
            version_node = group(f"{product}/{version}", version, groups[product])
            category_key = f"{product}/{version}/{category}"
            category_node = group(category_key, category, version_node)
            leaf = self.tree.AppendItem(category_node, path)
            self.tree.SetItemData(leaf, command)
        self.tree.ExpandAll()
        self.help.SetValue(i18n.text("command.select_hint"))

    def selected_command(self):
        item = self.tree.GetSelection()
        if not item.IsOk():
            return None
        command = self.tree.GetItemData(item)
        return command if isinstance(command, dict) and "command_path" in command else None

    def _select(self, _event):
        command = self.selected_command()
        if not command:
            return
        parameters = command.get("parameters") or []
        details = [str(command.get("command_path", "")),
                   f"{i18n.text('command.category')}: {command.get('category', '')}",
                   f"{i18n.text('command.product_version')}: {command.get('product_id', '')} {command.get('version_id', '')}",
                   f"{i18n.text('command.mode')}: {command.get('mode_scope', 'unknown')}",
                   f"{i18n.text('command.verification')}: {command.get('verification_status', 'unknown')}"]
        if parameters:
            details.append(f"{i18n.text('command.parameters')}: {', '.join(map(str, parameters))}")
        if command.get("preconditions"):
            details.append(f"{i18n.text('command.preconditions')}: {', '.join(command['preconditions'])}")
        self.help.SetValue("\n".join(details))

    def _insert(self, _event):
        command = self.selected_command()
        if command:
            self._on_insert(str(command.get("command_path", "")))
