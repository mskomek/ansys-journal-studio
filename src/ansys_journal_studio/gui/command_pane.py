"""Searchable command tree grouped by product, release, and category."""

from __future__ import annotations

import wx

from . import i18n
from .command_tree_actions import CommandTreeActions
from .browser_views import (
    browser_entries, documented_fields, is_command_ready, mode_matches, reference_form_labels,
    reference_workflows, search_text, workflow_group_labels,
)


class CommandBrowserPane(CommandTreeActions, wx.Panel):
    PAGE_SIZE = 250

    def __init__(self, parent, on_insert):
        super().__init__(parent)
        self._on_insert = on_insert
        self._commands = []
        self._packs = []
        self._reference_details = {}
        self._entries_cache = {}
        self._search_index = {}
        self._page = 0
        self._saved_page = 0
        self._filter_timer = None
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
        self.ready_only = wx.CheckBox(self, label=i18n.text("view.ready_only"))
        self.ready_only.SetName(i18n.text("view.ready_only"))
        self.search = wx.SearchCtrl(self)
        self.search.ShowCancelButton(True)
        self.search.SetDescriptiveText(i18n.text("field.command_search"))
        self.search.SetName(i18n.text("field.command_search"))
        self.count = wx.StaticText(self)
        self.previous = wx.Button(self, label=i18n.text("tree.previous"))
        self.next = wx.Button(self, label=i18n.text("tree.next"))
        self.previous.Enable(False)
        self.next.Enable(False)
        self.previous.Bind(wx.EVT_BUTTON, lambda _event: self._change_page(-1))
        self.next.Bind(wx.EVT_BUTTON, lambda _event: self._change_page(1))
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
        root.Add(self.ready_only, 0, wx.EXPAND | wx.LEFT | wx.RIGHT | wx.BOTTOM, self.FromDIP(6))
        root.Add(self.count, 0, wx.LEFT | wx.RIGHT, self.FromDIP(6))
        pages = wx.BoxSizer(wx.HORIZONTAL)
        pages.Add(self.previous, 0, wx.RIGHT, self.FromDIP(4))
        pages.Add(self.next)
        root.Add(pages, 0, wx.LEFT | wx.RIGHT, self.FromDIP(6))
        root.Add(self.tree, 2, wx.EXPAND | wx.LEFT | wx.RIGHT, self.FromDIP(6))
        root.Add(self.help, 1, wx.EXPAND | wx.ALL, self.FromDIP(6))
        actions = wx.BoxSizer(wx.HORIZONTAL)
        actions.AddStretchSpacer(1)
        actions.Add(self.insert_button, 0, wx.RIGHT, self.FromDIP(6))
        actions.Add(self.edit_button, 0)
        root.Add(actions, 0, wx.EXPAND | wx.LEFT | wx.RIGHT | wx.BOTTOM, self.FromDIP(6))
        self.SetSizer(root)
        self.bind_tree_actions()
        self.ready_only.Bind(wx.EVT_CHECKBOX, self._filter)
        self.search.Bind(wx.EVT_TEXT, self._schedule_filter)
        self.search.Bind(wx.EVT_SEARCHCTRL_CANCEL_BTN, self._clear_search)
        self.Bind(wx.EVT_WINDOW_DESTROY, self._destroyed)
        self.tree.Bind(wx.EVT_TREE_SEL_CHANGED, self._select)
        self.tree.Bind(wx.EVT_TREE_ITEM_ACTIVATED, self._insert)
        self.insert_button.Bind(wx.EVT_BUTTON, self._insert)
        self.edit_button.Bind(wx.EVT_BUTTON, self._insert_edit)
        self.set_language()

    def set_commands(self, commands, packs=()):
        self._commands = list(commands)
        self._packs = list(packs)
        self._entries_cache.clear()
        self._search_index = {self._command_key(row): search_text(row) for row in self._commands}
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
        self.view_choice.SetName(i18n.text("view.selector"))
        self.mode_choice.SetName(i18n.text("view.mode_selector"))
        for index, key in enumerate(("view.all_modes", "view.unknown", "view.meshing", "view.solution")):
            self.mode_choice.SetString(index, i18n.text(key))
        self.search.SetName(i18n.text("field.command_search"))
        self.search.SetDescriptiveText(i18n.text("field.command_search"))
        self.ready_only.SetLabel(i18n.text("view.ready_only"))
        self.ready_only.SetName(i18n.text("view.ready_only"))
        self.tree.SetName(i18n.text("access.command_browser"))
        self.insert_button.SetLabel(i18n.text("button.insert"))
        self.edit_button.SetLabel(i18n.text("tree.insert_edit"))
        self.previous.SetLabel(i18n.text("tree.previous"))
        self.next.SetLabel(i18n.text("tree.next"))
        self._update_count()

    def _update_count(self):
        shown = getattr(self, "_shown", 0)
        start = self._page * self.PAGE_SIZE + 1 if shown else 0
        self.count.SetLabel(i18n.text("tree.count").format(
            shown=shown, start=start, end=start + shown - 1 if shown else 0,
            total=getattr(self, "_total", 0)))

    def _schedule_filter(self, event):
        if self._filter_timer:
            self._filter_timer.Stop()
        self.tree.Enable(False)
        self.insert_button.Enable(False)
        self.edit_button.Enable(False)
        self._filter_timer = wx.CallLater(180, self._filter)
        event.Skip()

    def _clear_search(self, _event=None):
        self.search.ChangeValue("")
        self._filter()

    def _destroyed(self, event):
        if event.GetEventObject() is self and self._filter_timer:
            self._filter_timer.Stop()
        event.Skip()

    def _change_page(self, delta):
        self._page = max(0, min(self._last_page, self._page + delta))
        self._filter(reset_page=False)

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

    def _filter(self, _event=None, *, reset_page=True):
        if self._filter_timer:
            self._filter_timer.Stop()
            self._filter_timer = None
        query = self.search.GetValue().casefold().strip()
        selection = self._selection_key()
        if query and not self._searching:
            self._saved_selection = selection
            self._saved_page = self._page
        if not query and self._searching:
            selection = self._saved_selection
            page = self._saved_page
        else:
            page = 0 if reset_page else self._page
        self._searching = bool(query)
        product, release = self._context
        if self._view not in self._entries_cache:
            self._entries_cache[self._view] = browser_entries(self._commands, self._view, self._packs)
        entries = self._entries_cache[self._view]
        ready_only = self.ready_only.GetValue()
        items = [(groups, row) for groups, row in entries
                 if (not product or row.get("product_id") == product)
                 and (not release or row.get("version_id") == release)
                 and mode_matches(row.get("mode_scope"), self._mode)
                 and (not ready_only or is_command_ready(row))
                 and (not query or query in self._search_index[self._command_key(row)])]
        self._total = len(items)
        self._last_page = max(0, (len(items) - 1) // self.PAGE_SIZE)
        self._page = min(page, self._last_page)
        start = self._page * self.PAGE_SIZE
        visible = items[start:start + self.PAGE_SIZE]
        self._shown = len(visible)
        self.previous.Enable(self._page > 0)
        self.next.Enable(self._page < self._last_page)
        self._rendering = True
        self.insert_button.Enable(False)
        self.edit_button.Enable(False)
        self.tree.Freeze()
        try:
            self.tree.DeleteAllItems()
            root = self.tree.AddRoot("commands")
            self._nodes = {}
            self._reference_details = {}

            def group(key, label, parent):
                if key not in self._nodes:
                    item = self.tree.AppendItem(parent, label)
                    self.tree.SetItemData(item, key)
                    self._nodes[key] = item
                return self._nodes[key]

            if self._view == "workflow" and not query and not ready_only:
                for flow in reference_workflows(self._packs, product, release, self._mode):
                    parent = group(("group", "reference", flow["id"]),
                                   i18n.text(flow["label_key"]), root)
                    sources = {source["source_id"]: source for source in flow["sources"]}
                    for stage in flow["stages"]:
                        key = ("group", "reference", flow["id"], stage["id"])
                        label = i18n.text(stage["label_key"])
                        if stage.get("optional"):
                            label += " · " + i18n.text("workflow.optional")
                        group(key, label, parent)
                        source = sources[stage["source_id"]]
                        self._reference_details[key] = "\n".join((
                            label, i18n.text("workflow.reference_only"),
                            source["locator"], source["url"],
                        ))

            labels = workflow_group_labels(self._packs) if self._view == "workflow" else {}
            for groups, command in visible:
                parent = root
                for key, label in groups:
                    if key == ("group", "workflow", "unknown"):
                        label = i18n.text("view.unclassified")
                    elif key in labels:
                        label = i18n.text(labels[key])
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
            self.tree.Enable(True)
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
            self.help.SetValue(self._reference_details.get(
                self._selection_key(), i18n.text("command.select_hint")
            ))
            return
        details = [str(command.get("command_path", "")),
                   f"{i18n.text('command.category')}: {command.get('category') or command.get('legacy', {}).get('category', '')}",
                   f"{i18n.text('command.product_version')}: {command.get('product_id', '')} {command.get('version_id', '')}",
                   f"{i18n.text('command.mode')}: {command.get('mode_scope', 'unknown')}",
                   f"{i18n.text('command.verification')}: {command.get('verification_status', 'unknown')}"]
        if command.get("parameters"):
            details.append(f"{i18n.text('command.parameters')}: {', '.join(map(str, command['parameters']))}")
        forms = reference_form_labels(command)
        fields = documented_fields(command)
        if forms:
            details.append(f"{i18n.text('command.reference_forms')}:\n" + "\n".join(forms))
        elif fields:
            names = ", ".join(field["name"] for field in fields)
            details.append(f"{i18n.text('command.partial_fields')}: {names}")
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
