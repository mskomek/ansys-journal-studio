"""Load and retain the command catalog when the browser is shown."""

import json
import threading
from pathlib import Path

import wx


class FrameCommandsMixin:
    def command_browser(self):
        self.toggle_pane("commands", True)

    def _load_visible_command_browser(self):
        if not self._closing and self._aui.GetPane("commands").IsShown():
            self._ensure_command_catalog()

    def _ensure_command_catalog(self):
        if self._closing or self._catalog_loading or self._catalog_loaded:
            return
        self._catalog_loading = True
        registry = Path(__file__).resolve().parents[1] / "data" / "command_registry.json"

        def load():
            try:
                commands = json.loads(registry.read_text(encoding="utf-8")).get("commands", [])
            except (OSError, ValueError) as exc:
                wx.CallAfter(self._command_catalog_failed, exc)
            else:
                wx.CallAfter(self._commands_loaded, commands)

        threading.Thread(target=load, daemon=True, name="ansys-command-catalog").start()

    def _command_catalog_failed(self, exc):
        self._catalog_loading = False
        if not self._closing:
            self._lint_failed(exc)

    def _commands_loaded(self, commands):
        self._catalog_loading = False
        if not self._closing:
            self.command_pane.set_commands(commands)
            self._catalog_loaded = True

    def _insert_command(self, command):
        editor = self._active_editor()
        if editor:
            editor.AddText(command)
            editor.SetFocus()
