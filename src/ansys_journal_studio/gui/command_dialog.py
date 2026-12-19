"""Search dialog for the bundled Fluent command registry."""

from __future__ import annotations

import wx

from . import i18n


class CommandDialog(wx.Dialog):
    def __init__(self, parent, commands):
        super().__init__(parent, title=i18n.text("dialog.commands"), size=wx.Size(760, 600))
        self.commands = list(commands)
        self.filtered = list(self.commands)
        self.search = wx.SearchCtrl(self, style=wx.TE_PROCESS_ENTER)
        self.search.SetName(i18n.text("field.command_search"))
        self.list = wx.ListBox(self)
        self.list.SetName("Matching Fluent commands")
        self.insert_button = wx.Button(self, label=i18n.text("button.insert"))
        close_button = wx.Button(self, wx.ID_CANCEL)
        buttons = wx.BoxSizer(wx.HORIZONTAL)
        buttons.Add(self.insert_button, 0, wx.RIGHT, self.FromDIP(8))
        buttons.Add(close_button)
        sizer = wx.BoxSizer(wx.VERTICAL)
        sizer.Add(self.search, 0, wx.EXPAND | wx.ALL, self.FromDIP(8))
        sizer.Add(self.list, 1, wx.EXPAND | wx.LEFT | wx.RIGHT, self.FromDIP(8))
        sizer.Add(buttons, 0, wx.ALIGN_RIGHT | wx.ALL, self.FromDIP(8))
        self.SetSizer(sizer)
        self.search.Bind(wx.EVT_TEXT, self._filter)
        self.list.Bind(wx.EVT_LISTBOX_DCLICK, self._accept)
        self.insert_button.Bind(wx.EVT_BUTTON, self._accept)
        self._filter(None)

    def _filter(self, _event):
        query = self.search.GetValue().casefold()
        self.filtered = [item for item in self.commands
                         if query in str(item.get("command_path", "")).casefold()
                         or query in str(item.get("category", "")).casefold()]
        self.list.Set([str(item.get("command_path", "")) for item in self.filtered[:2000]])

    def _accept(self, _event):
        if self.list.GetSelection() != wx.NOT_FOUND:
            self.EndModal(wx.ID_OK)

    def selected_command(self) -> str:
        index = self.list.GetSelection()
        if index == wx.NOT_FOUND or index >= len(self.filtered):
            return ""
        return str(self.filtered[index].get("command_path", ""))
