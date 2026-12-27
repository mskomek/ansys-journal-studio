"""Template picker with an editable preview before creating a journal tab."""

from __future__ import annotations

from pathlib import Path

import wx

from . import i18n


class TemplateGalleryDialog(wx.Dialog):
    def __init__(self, parent, templates):
        super().__init__(parent, title=i18n.text("dialog.template"),
                         size=wx.Size(760, 560))
        self.templates = list(templates)
        self.list = wx.ListBox(self, choices=[path.stem for path in self.templates])
        self.list.SetName(i18n.text("access.template_gallery"))
        self.preview = wx.TextCtrl(self, style=wx.TE_MULTILINE | wx.TE_READONLY)
        self.preview.SetFont(wx.Font(wx.FontInfo().Family(wx.FONTFAMILY_TELETYPE)))
        self.create_button = wx.Button(self, wx.ID_OK, i18n.text("button.create"))
        self.create_button.SetDefault()
        self.create_button.Disable()
        cancel = wx.Button(self, wx.ID_CANCEL, i18n.text("button.close"))
        buttons = wx.BoxSizer(wx.HORIZONTAL)
        buttons.Add(self.create_button, 0, wx.RIGHT, self.FromDIP(8))
        buttons.Add(cancel)
        content = wx.BoxSizer(wx.HORIZONTAL)
        content.Add(self.list, 1, wx.EXPAND | wx.ALL, self.FromDIP(8))
        content.Add(self.preview, 2, wx.EXPAND | wx.ALL, self.FromDIP(8))
        root = wx.BoxSizer(wx.VERTICAL)
        root.Add(content, 1, wx.EXPAND)
        root.Add(buttons, 0, wx.ALIGN_RIGHT | wx.ALL, self.FromDIP(8))
        self.SetSizer(root)
        self.list.Bind(wx.EVT_LISTBOX, self._select)
        self.list.Bind(wx.EVT_LISTBOX_DCLICK, self._activate)
        if self.templates:
            self.list.SetSelection(0)
            self._select(None)

    def selected_template(self) -> tuple[Path, str] | None:
        index = self.list.GetSelection()
        if index == wx.NOT_FOUND:
            return None
        path = self.templates[index]
        return path, path.read_text(encoding="utf-8")

    def _select(self, _event):
        selected = self.selected_template()
        if selected:
            self.preview.SetValue(selected[1])
            self.create_button.Enable(True)

    def _activate(self, event):
        self._select(event)
        if self.create_button.IsEnabled():
            self.EndModal(wx.ID_OK)
