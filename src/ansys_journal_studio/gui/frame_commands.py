"""Load and retain the command catalog when the browser is shown."""

import threading

import wx

from ansys_journal_studio.core.commands.packs import load_catalog
from . import i18n
from .command_insertion import insert_command
from .browser_views import PRODUCTS
from .document_dialects import canonical_dialect, product_for_dialect


class FrameCommandsMixin:
    def toggle_command_checks(self):
        self._command_checks = not self._command_checks

    def command_browser(self):
        self.toggle_pane("commands", True)

    def _load_visible_command_browser(self):
        if not self._closing and self._aui.GetPane("commands").IsShown():
            self._ensure_command_catalog()

    def _ensure_command_catalog(self):
        if self._closing or self._catalog_loading or self._catalog_loaded:
            return
        self._catalog_loading = True
        def load():
            try:
                commands, workflows = load_catalog()
            except (OSError, ValueError) as exc:
                wx.CallAfter(self._command_catalog_failed, exc)
            else:
                wx.CallAfter(self._commands_loaded, commands, workflows)

        threading.Thread(target=load, daemon=True, name="ansys-command-catalog").start()

    def _bind_browser_context(self):
        self._product_override_editor = None
        for control in (self.product_choice, self.version_choice):
            control.Bind(wx.EVT_COMBOBOX, self._browser_context_changed)
            control.Bind(wx.EVT_CHOICE, self._browser_context_changed)
        if hasattr(self, "dialect_choice"):
            self.dialect_choice.Bind(wx.EVT_COMBOBOX, self._dialect_context_changed)
            self.dialect_choice.Bind(wx.EVT_CHOICE, self._dialect_context_changed)
        self._refresh_browser_context()

    def _refresh_browser_context(self):
        product = PRODUCTS.get(self.product_choice.GetValue(), "")
        self.command_pane.set_context(product, self.version_choice.GetValue())

    def _sync_product_for_dialect(self, dialect):
        product = product_for_dialect(dialect)
        label = next((name for name, ident in PRODUCTS.items() if ident == product), None)
        if label and hasattr(self, "product_choice"):
            self.product_choice.SetStringSelection(label)
        self._refresh_browser_context()

    def _update_context(self, editor):
        override = (
            editor is not None
            and editor is getattr(self, "_product_override_editor", None)
            and hasattr(self, "product_choice")
        )
        preserved = self.product_choice.GetValue() if override else None
        if not override:
            self._product_override_editor = None
        super()._update_context(editor)
        if override and preserved:
            self.product_choice.SetStringSelection(preserved)
            self._refresh_browser_context()

    def _dialect_context_changed(self, event):
        selected = self.dialect_choice.GetValue()
        editor = self._active_editor()
        if selected == i18n.text("choice.auto"):
            self._product_override_editor = None
            if editor:
                self._sync_product_for_dialect(editor.dialect)
        else:
            dialect = canonical_dialect(selected)
            self._product_override_editor = None
            if editor:
                editor.dialect = dialect
                self._dialect = dialect
            self._sync_product_for_dialect(dialect)
        if hasattr(self, "_context_label"):
            self.SetStatusText(self._context_label(editor), 1)
        event.Skip()

    def _browser_context_changed(self, event):
        editor = self._active_editor()
        if event.GetEventObject() is self.product_choice and editor is not None:
            self._product_override_editor = editor
        if editor:
            editor.version_id = self.version_choice.GetValue()
        self._refresh_browser_context()
        if hasattr(self, "_context_label"):
            self.SetStatusText(self._context_label(editor), 1)
        event.Skip()

    def _command_catalog_failed(self, exc):
        self._catalog_loading = False
        if not self._closing:
            self._lint_failed(exc)

    def _commands_loaded(self, commands, workflows=()):
        self._catalog_loading = False
        if not self._closing:
            self.command_pane.set_commands(commands, workflows)
            self._catalog_loaded = True

    def _insert_command(self, command, edit=False):
        insert_command(self, command, edit)

    def set_language(self, language):
        status_bar = self.GetStatusBar()
        current_status = status_bar.GetStatusText(0) if status_bar else ""
        status_key = next(
            (key for key in ("status.ready", "status.cancelled", "message.lint_error")
             if current_status == i18n.text(key)),
            None,
        )
        super().set_language(language)
        for button, key in getattr(self, "_toolbar_buttons", ()):
            button.SetLabel(
                i18n.text("toolbar.lint") if key == "action.lint" else i18n.toolbar_label(key)
            )
            button.SetToolTip(i18n.text(key))
        toolbar = self.GetToolBar()
        if toolbar is not None:
            toolbar.Realize()
        if status_bar is not None:
            if status_key is not None or not current_status:
                self.SetStatusText(i18n.text(status_key or "status.ready"), 0)
            editor = self._active_editor()
            if editor is not None:
                pos = editor.GetCurrentPos()
                self._cursor_changed(editor.GetCurrentLine() + 1, editor.GetColumn(pos) + 1)
            else:
                self._cursor_changed(1, 1)
            self._set_status_counts(self.diagnostics.counts())
        self._aui.Update()
