"""Metadata-driven command editor with a live, non-executing preview."""

import wx

from ansys_journal_studio.core.commands.render import render_command
from . import i18n
from .command_edit_model import (
    active_names,
    command_summary,
    draft_comment,
    format_default_value,
    format_parameter_hint,
    format_status_summary,
    has_evidenced_literal_default,
    is_parameter_required,
    parameter_placeholder,
    parse_input,
)


class CommandEditDialog(wx.Dialog):
    def __init__(self, parent, command):
        super().__init__(parent, title=i18n.text("tree.insert_edit"),
                         style=wx.DEFAULT_DIALOG_STYLE | wx.RESIZE_BORDER,
                         size=parent.FromDIP(wx.Size(580, 560)))
        self.command = command
        self.result_text = None
        self.fields = {}
        self._initial_values = {}
        root = wx.BoxSizer(wx.VERTICAL)
        header_row = wx.BoxSizer(wx.HORIZONTAL)
        self.header_label = wx.StaticText(self, label=command.get("command_path", ""))
        self.header_label.SetFont(self.header_label.GetFont().Bold())
        header_row.Add(self.header_label, 1, wx.ALIGN_CENTER_VERTICAL)
        language = str(command.get("language") or "").strip()
        self.language_badge = wx.StaticText(self, label=f"[{language}]") if language else None
        if self.language_badge is not None:
            header_row.Add(self.language_badge, 0, wx.LEFT | wx.ALIGN_CENTER_VERTICAL, 8)
        root.Add(header_row, 0, wx.EXPAND | wx.ALL, 8)
        summary = command_summary(command)
        self.summary_label = wx.StaticText(self, label=summary) if summary else None
        if self.summary_label is not None:
            self.summary_label.Wrap(parent.FromDIP(520))
            root.Add(self.summary_label, 0, wx.LEFT | wx.RIGHT | wx.BOTTOM, 8)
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
        self.status_label = wx.StaticText(self, label="")
        root.Add(self.status_label, 0, wx.LEFT | wx.RIGHT | wx.TOP, 8)
        self.preview = wx.TextCtrl(self, style=wx.TE_MULTILINE | wx.TE_READONLY)
        self.preview.SetFont(wx.Font(wx.FontInfo().Family(wx.FONTFAMILY_TELETYPE)))
        root.Add(self.preview, 1, wx.EXPAND | wx.ALL, 8)
        buttons = wx.BoxSizer(wx.HORIZONTAL)
        self.reset_button = wx.Button(self, label=i18n.text("edit.reset"))
        self.copy_button = wx.Button(self, label=i18n.text("edit.copy_preview"))
        self.draft = wx.Button(self, label=i18n.text("edit.draft"))
        self.insert = wx.Button(self, wx.ID_OK, label=i18n.text("button.insert"))
        cancel = wx.Button(self, wx.ID_CANCEL)
        for button in (self.reset_button, self.copy_button, self.draft, self.insert, cancel):
            buttons.Add(button, 0, wx.ALL, 4)
        root.Add(buttons, 0, wx.ALIGN_RIGHT | wx.RIGHT, 8)
        self.SetSizer(root)
        self.insert.SetDefault()
        self.draft.Enable(bool(draft_comment(command)))
        self.reset_button.Bind(wx.EVT_BUTTON, self._reset)
        self.copy_button.Bind(wx.EVT_BUTTON, self._copy_preview)
        self.draft.Bind(wx.EVT_BUTTON, self._draft)
        self.insert.Bind(wx.EVT_BUTTON, self._accept)
        self._refresh()
        self._focus_initial_control()

    def _add_field(self, parameter):
        panel = wx.Panel(self.scroll)
        layout = wx.BoxSizer(wx.VERTICAL)
        name = parameter["name"]
        use = wx.CheckBox(panel, label=f"{i18n.text('edit.use_value')} · {name}")
        layout.Add(use, 0, wx.EXPAND | wx.ALL, 3)
        default = parameter["default"]
        evidenced_literal = has_evidenced_literal_default(parameter, self.command)
        hint = format_parameter_hint(parameter, i18n.text, command=self.command)
        hint_label = wx.StaticText(panel, label=hint)
        layout.Add(hint_label, 0, wx.LEFT | wx.RIGHT, 3)
        kind = parameter["type"]
        if kind in ("boolean", "enum"):
            choices = [False, True] if kind == "boolean" else parameter["choices"]
            control = wx.Choice(panel, choices=[str(value) for value in choices])
            selected = (
                next(
                    (i for i, value in enumerate(choices)
                     if type(value) is type(default.get("value"))
                     and value == default.get("value")),
                    0,
                )
                if evidenced_literal
                else 0
            )
            control.SetSelection(selected)
            control.Bind(wx.EVT_CHOICE, lambda event: self._changed(event, use))
            self._initial_values[name] = selected
        else:
            choices = None
            text = format_default_value(default["value"]) if evidenced_literal else ""
            control = wx.TextCtrl(panel, value=text)
            placeholder = parameter_placeholder(parameter, i18n.text, command=self.command)
            if placeholder:
                control.SetHint(placeholder)
            control.Bind(wx.EVT_TEXT, lambda event: self._changed(event, use))
            self._initial_values[name] = text
        description = str(parameter.get("description") or "").strip()
        if description:
            panel.SetToolTip(description)
            hint_label.SetToolTip(description)
            control.SetToolTip(description)
        use.Bind(wx.EVT_CHECKBOX, self._changed)
        layout.Add(control, 0, wx.EXPAND | wx.ALL, 3)
        panel.SetSizer(layout)
        self.rows.Add(panel, 0, wx.EXPAND | wx.BOTTOM, 5)
        self.fields[name] = (parameter, panel, use, control, choices)

    def _focus_initial_control(self):
        active = getattr(self, "_active_names", list(self.fields))
        candidates = []
        for name in active:
            if name not in self.fields:
                continue
            parameter, _panel, _use, control, choices = self.fields[name]
            required = is_parameter_required(parameter, self.command)
            is_empty = choices is None and not control.GetValue().strip()
            priority = (0 if (required and is_empty) else 1 if required else 2 if is_empty else 3)
            candidates.append((priority, control))
        if candidates:
            min(candidates, key=lambda item: item[0])[1].SetFocus()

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
        active_order = active_names(self.command, values)
        self._active_names = active_order
        active = set(active_order)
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
        self.copy_button.Enable(ready)
        self.status_label.SetLabel(format_status_summary(result, errors, i18n.text))
        if ready:
            message = result.text
            if self.command.get("extensions", {}).get("documented_subset"):
                message += "\n" + "\n".join(result.warnings)
        else:
            message = "\n".join([f"{name}: {error}" for name, error in errors.items()] + list(result.errors))
        self.preview.ChangeValue(message)

    def _reset(self, _event=None):
        for name, (_parameter, _panel, use, control, choices) in self.fields.items():
            use.SetValue(False)
            initial = self._initial_values[name]
            if choices is not None:
                control.SetSelection(initial)
            else:
                control.ChangeValue(initial)
        self._refresh()
        self._focus_initial_control()

    def _copy_preview(self, _event=None):
        if not (self._result.ready and self.copy_button.IsEnabled()):
            return False
        if wx.TheClipboard.Open():
            try:
                wx.TheClipboard.SetData(wx.TextDataObject(self._result.text))
            finally:
                wx.TheClipboard.Close()
            self.status_label.SetLabel(i18n.text("edit.status_copied"))
            return True
        return False

    def _accept(self, _event):
        if self._result.ready and self.insert.IsEnabled():
            self.result_text = self._result.text
            self.EndModal(wx.ID_OK)

    def _draft(self, _event):
        self.result_text = draft_comment(self.command)
        self.EndModal(wx.ID_OK)
