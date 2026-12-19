"""Rule detail card and no-selection summary for the workbench."""

from __future__ import annotations

import wx

from . import i18n
from .reports import allowed_documentation_url


class RuleDetailsPane(wx.Panel):
    def __init__(self, parent, on_open_docs, on_apply_fix):
        super().__init__(parent)
        self._open_docs = on_open_docs
        self._apply_fix = on_apply_fix
        self._diagnostic = None
        root = wx.BoxSizer(wx.VERTICAL)
        self.placeholder = wx.StaticText(self, label="")
        self.placeholder.Wrap(self.FromDIP(260))
        self.card = wx.Panel(self)
        card = wx.BoxSizer(wx.VERTICAL)
        self.badge = wx.StaticText(self.card, label="")
        self.rule = wx.StaticText(self.card, label="")
        self.title = wx.StaticText(self.card, label="")
        self.message = wx.StaticText(self.card, label="")
        self.explanation_label = wx.StaticText(self.card, label=i18n.text("details.explanation"))
        self.explanation = wx.StaticText(self.card, label="")
        self.fix_label = wx.StaticText(self.card, label=i18n.text("details.suggested_fix"))
        self.fix = wx.TextCtrl(self.card, style=wx.TE_MULTILINE | wx.TE_READONLY)
        for control in (self.badge, self.rule, self.title, self.message,
                        self.explanation_label, self.explanation, self.fix_label, self.fix):
            card.Add(control, 0 if control is not self.fix else 1,
                     wx.EXPAND | wx.ALL, self.FromDIP(5))
        actions = wx.BoxSizer(wx.VERTICAL)
        self.copy_button = wx.Button(self.card, label=i18n.text("button.copy_fix"))
        self.apply_button = wx.Button(self.card, label=i18n.text("button.apply_fix"))
        self.docs_button = wx.Button(self.card, label=i18n.text("button.open_docs"))
        for button in (self.copy_button, self.apply_button, self.docs_button):
            actions.Add(button, 0, wx.EXPAND | wx.BOTTOM, self.FromDIP(4))
        card.Add(actions, 0, wx.EXPAND | wx.ALL, self.FromDIP(5))
        self.card.SetSizer(card)
        root.Add(self.placeholder, 1, wx.EXPAND | wx.ALL, self.FromDIP(12))
        root.Add(self.card, 1, wx.EXPAND)
        self.SetSizer(root)
        self.copy_button.Bind(wx.EVT_BUTTON, self.copy_fix)
        self.apply_button.Bind(wx.EVT_BUTTON, self._apply_selected_fix)
        self.docs_button.Bind(wx.EVT_BUTTON, self._open_selected_docs)
        self.show_summary({"error": 0, "warning": 0, "info": 0}, "")

    def show_summary(self, counts: dict[str, int], context: str):
        self._diagnostic = None
        self.card.Hide()
        self.placeholder.SetLabel(
            f"{context}\n\n{i18n.text('details.file_summary').format(**counts)}"
            f"\n\n{i18n.text('details.select_hint')}"
        )
        self.placeholder.Wrap(max(self.FromDIP(180), self.GetClientSize().width - self.FromDIP(24)))
        self.placeholder.Show()
        self.copy_button.Disable()
        self.apply_button.Disable()
        self.docs_button.Disable()
        self.Layout()

    def show_diagnostic(self, item):
        self._diagnostic = item
        self.card.Hide()
        self.placeholder.Hide()
        for control in (self.badge, self.rule, self.title, self.message, self.explanation):
            control.SetLabel("")
        self.fix.ChangeValue("")
        severity = getattr(getattr(item, "severity", "info"), "value", getattr(item, "severity", "info"))
        code = getattr(item, "code", "")
        message = getattr(item, "message", "")
        explanation = getattr(item, "explanation", "") or message
        fix = getattr(item, "suggested_fix", "")
        source = getattr(item, "source_url", "")
        self.badge.SetLabel(i18n.text(f"severity.{severity}"))
        self.badge.SetForegroundColour(_severity_colour(severity))
        self.rule.SetLabel(str(code))
        title = getattr(item, "source_title", "") or getattr(item, "title", "")
        self.title.SetLabel(title or message.split(".", 1)[0] or str(code))
        self.message.SetLabel(message)
        self.explanation.SetLabel(explanation)
        self.fix.ChangeValue(fix)
        for control in (self.badge, self.rule, self.title, self.message, self.explanation):
            control.Wrap(max(self.FromDIP(180), self.GetClientSize().width - self.FromDIP(24)))
        self.copy_button.Enable(bool(fix))
        self.apply_button.Enable(bool(getattr(item, "safe_fix", None)))
        self.docs_button.Enable(allowed_documentation_url(source))
        for control in (self.badge, self.rule, self.title, self.message, self.explanation):
            control.InvalidateBestSize()
        self.card.Show()
        self.card.Layout()
        self.Layout()
        for control in self.card.GetChildren():
            control.Refresh()

    def set_language(self):
        self.explanation_label.SetLabel(i18n.text("details.explanation"))
        self.fix_label.SetLabel(i18n.text("details.suggested_fix"))
        self.copy_button.SetLabel(i18n.text("button.copy_fix"))
        self.apply_button.SetLabel(i18n.text("button.apply_fix"))
        self.docs_button.SetLabel(i18n.text("button.open_docs"))

    def copy_fix(self, _event=None):
        value = self.fix.GetValue()
        if value and wx.TheClipboard.Open():
            wx.TheClipboard.SetData(wx.TextDataObject(value))
            wx.TheClipboard.Close()

    def _apply_selected_fix(self, _event=None):
        if self._diagnostic is not None:
            self._apply_fix(self._diagnostic, self._diagnostic.safe_fix)

    def _open_selected_docs(self, _event=None):
        if self._diagnostic is not None:
            self._open_docs(self._diagnostic)


def _severity_colour(severity: str) -> wx.Colour:
    dark = _is_dark_system()
    return {
        "error": wx.Colour(255, 125, 120) if dark else wx.Colour(175, 35, 35),
        "warning": wx.Colour(255, 205, 100) if dark else wx.Colour(150, 95, 0),
        "info": wx.Colour(135, 185, 255) if dark else wx.Colour(35, 90, 155),
    }.get(severity, wx.SystemSettings.GetColour(wx.SYS_COLOUR_WINDOWTEXT))


def _is_dark_system() -> bool:
    colour = wx.SystemSettings.GetColour(wx.SYS_COLOUR_WINDOW)
    return colour.Red() + colour.Green() + colour.Blue() < 384
