"""Load and retain the command catalog when the browser is shown."""

import threading

import wx

from ansys_journal_studio.core.commands.packs import available_packs, load_pack
from .command_insertion import insert_command
from .browser_views import PRODUCTS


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
                commands = [row for product, release in available_packs()
                            for row in load_pack(product, release)["commands"]]
            except (OSError, ValueError) as exc:
                wx.CallAfter(self._command_catalog_failed, exc)
            else:
                wx.CallAfter(self._commands_loaded, commands)

        threading.Thread(target=load, daemon=True, name="ansys-command-catalog").start()

    def _bind_browser_context(self):
        self.product_choice.Bind(wx.EVT_CHOICE, self._browser_context_changed)
        self.version_choice.Bind(wx.EVT_CHOICE, self._browser_context_changed)
        self._refresh_browser_context()

    def _refresh_browser_context(self):
        product = PRODUCTS.get(self.product_choice.GetValue(), "")
        self.command_pane.set_context(product, self.version_choice.GetValue())

    def _browser_context_changed(self, event):
        editor = self._active_editor()
        if editor:
            editor.version_id = self.version_choice.GetValue()
        self._refresh_browser_context()
        event.Skip()

    def _command_catalog_failed(self, exc):
        self._catalog_loading = False
        if not self._closing:
            self._lint_failed(exc)

    def _commands_loaded(self, commands):
        self._catalog_loading = False
        if not self._closing:
            self.command_pane.set_commands(commands)
            self._catalog_loaded = True

    def _insert_command(self, command, edit=False):
        insert_command(self, command, edit)
