"""Searchable command tree grouped by product, release, and category."""

from __future__ import annotations

import wx

from . import i18n
from .command_tree_actions import CommandTreeActions
from .browser_views import browser_entries, search_text


class CommandBrowserPane(CommandTreeActions, wx.Panel):
    def __init__(self, parent, on_insert):
        super().__init__(parent)
        self._on_insert = on_insert
        self._commands = []
        self._packs = []
        self._context = (None, None)
        self._view = "workflow"
        self.view_choice = wx.Choice(self, choices=[i18n.text("view.workflow"),
                                                     i18n.text("view.tree"), "A–Z"])
        self.view_choice.SetSelection(0)
        self.view_choice.Bind(wx.EVT_CHOICE, self._view_changed)
        self.mode_choice = wx.Choice(self, choices=[i18n.text(key) for key in
                                                    ("view.all_modes", "view.unknown",
                                                     "view.meshing", "view.solution")])
        self.mode_choice.SetSelection(0)
        self.mode_choice.Bind(wx.EVT_CHOICE, self._mode_changed)
        self._mode = None
        self._nodes = {}
        self._saved_selection = None
        self.search = wx.SearchCtrl(self)
        self.search.SetDescriptiveText(i18n.text("field.command_search"))
        self.search.SetName(i18n.text("field.command_search"))
        self.count = wx.StaticText(self)
        self.tree = wx.TreeCtrl(self, style=wx.TR_HAS_BUTTONS | wx.TR_LINES_AT_ROOT |
                                wx.TR_HIDE_ROOT)
        self.tree.SetName(i18n.text("access.command_browser"))
        self.help = wx.TextCtrl(self, style=wx.TE_MULTILINE | wx.TE_READONLY)
        self.insert_button = wx.Button(self, label=i18n.text("button.insert"))
        self.insert_button.Enable(False)
        self.edit_button = wx.Button(self, label=i18n.text("tree.insert_edit"))
        self.edit_button.Enable(False)
        root = wx.BoxSizer(wx.VERTICAL)
        root.Add(self.view_choice, 0, wx.EXPAND | wx.ALL, self.FromDIP(6))
        root.Add(self.mode_choice, 0, wx.EXPAND | wx.LEFT | wx.RIGHT, self.FromDIP(6))
        root.Add(self.search, 0, wx.EXPAND | wx.ALL, self.FromDIP(6))
        root.Add(self.count, 0, wx.LEFT | wx.RIGHT, self.FromDIP(6))
        root.Add(self.tree, 2, wx.EXPAND | wx.LEFT | wx.RIGHT, self.FromDIP(6))
        root.Add(self.help, 1, wx.EXPAND | wx.ALL, self.FromDIP(6))
        root.Add(self.insert_button, 0, wx.ALIGN_RIGHT | wx.ALL, self.FromDIP(6))
        root.Add(self.edit_button, 0, wx.ALIGN_RIGHT | wx.ALL, self.FromDIP(6))
        self.SetSizer(root)
        self.bind_tree_actions()
        self.search.Bind(wx.EVT_TEXT, self._filter)
        self.tree.Bind(wx.EVT_TREE_SEL_CHANGED, self._select)
        self.tree.Bind(wx.EVT_TREE_ITEM_ACTIVATED, self._insert)
        self.insert_button.Bind(wx.EVT_BUTTON, self._insert)
        self.edit_button.Bind(wx.EVT_BUTTON, self._insert_edit)
        self.set_language()

    def set_commands(self, commands, packs=()):
        self._commands = list(commands)
        self._packs = list(packs)
        if not self._expanded and not self._state_restored:
            self._expanded.add(("group", "workflow", "unknown"))
        self._filter()

    def set_context(self, product=None, release=None):
        context = (product, release)
        if context != self._context:
            self._context = context
            self._filter()

    def set_view(self, view):
        self._view = view
        self.view_choice.SetSelection(("workflow", "tree", "az").index(view))
        self._filter()

    def _view_changed(self, _event):
        self.set_view(("workflow", "tree", "az")[self.view_choice.GetSelection()])

    def _mode_changed(self, _event):
        self._mode = (None, "unknown", "meshing", "solution")[self.mode_choice.GetSelection()]
        self._filter()

    def set_language(self):
        self.view_choice.SetString(0, i18n.text("view.workflow"))
        self.view_choice.SetString(1, i18n.text("view.tree"))
        for index, key in enumerate(("view.all_modes", "view.unknown", "view.meshing", "view.solution")):
            self.mode_choice.SetString(index, i18n.text(key))
        self.search.SetName(i18n.text("field.command_search"))
        self.search.SetDescriptiveText(i18n.text("field.command_search"))
        self.tree.SetName(i18n.text("access.command_browser"))
        self.insert_button.SetLabel(i18n.text("button.insert"))
        self.edit_button.SetLabel(i18n.text("tree.insert_edit"))
        self._update_count()

    def _update_count(self):
        self.count.SetLabel(i18n.text("tree.count").format(
            shown=getattr(self, "_shown", 0), total=getattr(self, "_total", 0)))

    def _selection_key(self):
        item = self.tree.GetSelection()
        if not item.IsOk():
            return None
        data = self.tree.GetItemData(item)
        if isinstance(data, tuple):
            return data
        if isinstance(data, dict):
            return self._command_key(data)
        return None

    @staticmethod
    def _command_key(command):
        return ("command", str(command.get("command_id") or (
            command.get("product_id"), command.get("version_id"), command.get("command_path"))))

    def _filter(self, _event=None):
        query = self.search.GetValue().casefold().strip()
        selection = self._selection_key()
        if query and not self._searching:
            self._saved_selection = selection
        if not query and self._searching:
            selection = self._saved_selection
        self._searching = bool(query)
        product, release = self._context
        entries = browser_entries(self._commands, self._view, self._packs)
        items = [(groups, row) for groups, row in entries
                 if (not product or row.get("product_id") == product)
                 and (not release or row.get("version_id") == release)
                 and (not self._mode or row.get("mode_scope") == self._mode)
                 and (not query or query in search_text(row))]
        self._total = len({self._command_key(row) for _, row in items})
        self._shown = min(len(items), 5000)
        self._rendering = True
        self.insert_button.Enable(False)
        self.edit_button.Enable(False)
        self.tree.Freeze()
        try:
            self.tree.DeleteAllItems()
            root = self.tree.AddRoot("commands")
            self._nodes = {}

            def group(key, label, parent):
                if key not in self._nodes:
                    item = self.tree.AppendItem(parent, label)
                    self.tree.SetItemData(item, key)
                    self._nodes[key] = item
                return self._nodes[key]

            for groups, command in items[:5000]:
                parent = root
                for key, label in groups:
                    if key == ("group", "workflow", "unknown"):
                        label = i18n.text("view.unclassified")
                    parent = group(key, label, parent)
                leaf = self.tree.AppendItem(parent, str(command.get("command_path", "")))
                self.tree.SetItemData(leaf, command)
                self._nodes.setdefault(self._command_key(command), leaf)
            for key, item in self._nodes.items():
                if key[0] == "group" and (query or key in self._expanded):
                    self.tree.Expand(item)
            if selection in self._nodes:
                self.tree.SelectItem(self._nodes[selection])
                self.insert_button.Enable(bool(self.selected_command()))
                self.edit_button.Enable(bool(self.selected_command()))
            else:
                self.help.SetValue(i18n.text("command.select_hint"))
        finally:
            self.tree.Thaw()
            self._rendering = False
        self._update_count()

    def selected_command(self):
        item = self.tree.GetSelection()
        if not item.IsOk():
            return None
        command = self.tree.GetItemData(item)
        return command if isinstance(command, dict) and "command_path" in command else None

    def _select(self, _event):
        command = self.selected_command()
        self.insert_button.Enable(bool(command))
        self.edit_button.Enable(bool(command))
        if not command:
            self.help.SetValue(i18n.text("command.select_hint"))
            return
        details = [str(command.get("command_path", "")),
                   f"{i18n.text('command.category')}: {command.get('category') or command.get('legacy', {}).get('category', '')}",
                   f"{i18n.text('command.product_version')}: {command.get('product_id', '')} {command.get('version_id', '')}",
                   f"{i18n.text('command.mode')}: {command.get('mode_scope', 'unknown')}",
                   f"{i18n.text('command.verification')}: {command.get('verification_status', 'unknown')}"]
        if command.get("parameters"):
            details.append(f"{i18n.text('command.parameters')}: {', '.join(map(str, command['parameters']))}")
        if command.get("preconditions"):
            details.append(f"{i18n.text('command.preconditions')}: {', '.join(command['preconditions'])}")
        self.help.SetValue("\n".join(details))

    def _insert(self, _event):
        command = self.selected_command()
        if command:
            self._on_insert(command)

    def _insert_edit(self, _event):
        command = self.selected_command()
        if command:
            self._on_insert(command, edit=True)
