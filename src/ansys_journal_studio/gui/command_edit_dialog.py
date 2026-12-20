"""Metadata-driven command editor with a live, non-executing preview."""

import json

import wx

from ansys_journal_studio.core.commands.render import render_command
from . import i18n
from .command_edit_model import active_names, draft_comment, parse_input


class CommandEditDialog(wx.Dialog):
    def __init__(self, parent, command):
        super().__init__(parent, title=i18n.text("tree.insert_edit"),
                         style=wx.DEFAULT_DIALOG_STYLE | wx.RESIZE_BORDER,
                         size=parent.FromDIP(wx.Size(540, 520)))
        self.command = command
        self.result_text = None
        self.fields = {}
        root = wx.BoxSizer(wx.VERTICAL)
        root.Add(wx.StaticText(self, label=command.get("command_path", "")), 0, wx.ALL, 8)
        if command.get("language") == "aqwa-record":
            root.Add(wx.StaticText(self, label=i18n.text("edit.aqwa_si")), 0, wx.LEFT | wx.RIGHT, 8)
        if command.get("extensions", {}).get("tui_inline_form") == "example":
            root.Add(wx.StaticText(self, label=i18n.text("edit.tui_inline")), 0, wx.LEFT | wx.RIGHT, 8)
        self.scroll = wx.ScrolledWindow(self, style=wx.VSCROLL)
        self.scroll.SetScrollRate(0, 12)
        self.rows = wx.BoxSizer(wx.VERTICAL)
        self.scroll.SetSizer(self.rows)
        root.Add(self.scroll, 1, wx.EXPAND | wx.ALL, 8)
        for parameter in command.get("parameters", []):
            self._add_field(parameter)
        root.Add(wx.StaticText(self, label=i18n.text("edit.preview")), 0, wx.LEFT, 8)
        self.preview = wx.TextCtrl(self, style=wx.TE_MULTILINE | wx.TE_READONLY)
        root.Add(self.preview, 1, wx.EXPAND | wx.ALL, 8)
        buttons = wx.BoxSizer(wx.HORIZONTAL)
        self.draft = wx.Button(self, label=i18n.text("edit.draft"))
        self.insert = wx.Button(self, wx.ID_OK, label=i18n.text("button.insert"))
        cancel = wx.Button(self, wx.ID_CANCEL)
        for button in (self.draft, self.insert, cancel):
            buttons.Add(button, 0, wx.ALL, 4)
        root.Add(buttons, 0, wx.ALIGN_RIGHT | wx.RIGHT, 8)
        self.SetSizer(root)
        self.draft.Enable(bool(draft_comment(command)))
        self.draft.Bind(wx.EVT_BUTTON, self._draft)
        self.insert.Bind(wx.EVT_BUTTON, self._accept)
        self._refresh()

    def _add_field(self, parameter):
        panel = wx.Panel(self.scroll)
        layout = wx.BoxSizer(wx.VERTICAL)
        name = parameter["name"]
        use = wx.CheckBox(panel, label=f"{i18n.text('edit.use_value')} · {name}")
        layout.Add(use, 0, wx.EXPAND | wx.ALL, 3)
        default = parameter["default"]
        hint = f"{parameter['type']} · {default['kind']} · {parameter.get('units', '')}"
        layout.Add(wx.StaticText(panel, label=hint), 0, wx.LEFT | wx.RIGHT, 3)
        kind = parameter["type"]
        if kind in ("boolean", "enum"):
            choices = [False, True] if kind == "boolean" else parameter["choices"]
            control = wx.Choice(panel, choices=[str(value) for value in choices])
            selected = next((i for i, value in enumerate(choices)
                             if type(value) is type(default.get("value"))
                             and value == default.get("value")), 0)
            control.SetSelection(selected)
            control.Bind(wx.EVT_CHOICE, lambda event: self._changed(event, use))
        else:
            choices = None
            value = default.get("value", "")
            text = json.dumps(value, ensure_ascii=False) if isinstance(value, list) else str(value)
            control = wx.TextCtrl(panel, value=text)
            control.Bind(wx.EVT_TEXT, lambda event: self._changed(event, use))
        use.Bind(wx.EVT_CHECKBOX, self._changed)
        layout.Add(control, 0, wx.EXPAND | wx.ALL, 3)
        panel.SetSizer(layout)
        self.rows.Add(panel, 0, wx.EXPAND | wx.BOTTOM, 5)
        self.fields[name] = (parameter, panel, use, control, choices)

    def _changed(self, event, use=None):
        if use is not None:
            use.SetValue(True)
        self._refresh()
        event.Skip()

    def _refresh(self):
        values, errors = {}, {}
        for name, (parameter, _panel, use, control, choices) in self.fields.items():
            if use.GetValue():
                try:
                    values[name] = (choices[control.GetSelection()] if choices is not None
                                    else parse_input(parameter, control.GetValue()))
                except (ValueError, IndexError) as exc:
                    errors[name] = str(exc)
        active = set(active_names(self.command, values))
        for name, (_parameter, panel, _use, _control, _choices) in self.fields.items():
            panel.Show(name in active)
        self.scroll.Layout()
        self.scroll.FitInside()
        values = {name: value for name, value in values.items() if name in active}
        errors = {name: error for name, error in errors.items() if name in active}
        result = render_command(self.command, values)
        self._result = result
        ready = result.ready and not errors
        self.insert.Enable(ready)
        if ready:
            message = result.text
            if self.command.get("extensions", {}).get("documented_subset"):
                message += "\n" + "\n".join(result.warnings)
        else:
            message = "\n".join([f"{name}: {error}" for name, error in errors.items()] + list(result.errors))
        self.preview.ChangeValue(message)

    def _accept(self, _event):
        if self._result.ready and self.insert.IsEnabled():
            self.result_text = self._result.text
            self.EndModal(wx.ID_OK)

    def _draft(self, _event):
        self.result_text = draft_comment(self.command)
        self.EndModal(wx.ID_OK)
