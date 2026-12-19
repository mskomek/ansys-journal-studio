"""Dockable ANSYS journal workbench and UI orchestration."""

from __future__ import annotations

import json
import threading
import webbrowser
from pathlib import Path

import wx
import wx.aui as aui

from ansys_journal_studio.core.ansys_lint.api import collect_files, lint_file, lint_text
from ansys_journal_studio.core.ansys_lint.detection import detect
from ansys_journal_studio.core.ansys_lint.model import LintOptions
from . import i18n
from .chrome import build_menus, build_toolbar
from .frame_preferences import FramePreferencesMixin
from .command_pane import CommandBrowserPane
from .details import RuleDetailsPane
from .diagnostics import DiagnosticsPane
from .editor import JournalEditor
from .preferences import read_preferences, write_preferences
from .project_tree import ProjectTree
from .reports import allowed_documentation_url
from .template_gallery import TemplateGalleryDialog
from .welcome import WelcomePanel


class AnsysFrame(FramePreferencesMixin, wx.Frame):
    def __init__(self, parent=None, initial_path: str | Path | None = None):
        super().__init__(parent, title=i18n.text("app.title"), size=wx.Size(1280, 820))
        self.SetName(i18n.text("access.main_window"))
        self._aui = aui.AuiManager(self)
        self._cancel = threading.Event()
        self._root: Path | None = None
        self._recent: list[str] = []
        self._diagnostics = []
        self._dialect = ""
        self._config = wx.Config("AnsysJournalStudio")
        self._preferences = read_preferences(self._config)
        self._auto_lint = self._preferences["auto_lint"]
        self._language = "en"
        i18n.set_language(self._language)
        self._build_controls()
        self._default_perspective = self._aui.SavePerspective()
        self._restore_layout()
        build_menus(self)
        build_toolbar(self)
        self.set_language(self._language)
        self.Bind(wx.EVT_CLOSE, self._on_close)
        if initial_path:
            path = Path(initial_path)
            self.open_folder(path) if path.is_dir() else self.open_file(path)

    def _build_controls(self):
        self.project_tree = ProjectTree(self, self.open_file, self._set_status)
        self.tree = self.project_tree.tree
        self.center = wx.Panel(self)
        center_sizer = wx.BoxSizer(wx.VERTICAL)
        self.center_book = wx.Simplebook(self.center)
        self.welcome = WelcomePanel(self.center_book, self._open_file_dialog,
                                    self._open_folder_dialog, self.new_from_template,
                                    self.open_file)
        self.notebook = aui.AuiNotebook(
            self.center_book, style=aui.AUI_NB_DEFAULT_STYLE | aui.AUI_NB_CLOSE_ON_ACTIVE_TAB)
        self.notebook.SetName(i18n.text("access.editor"))
        self.center_book.AddPage(self.welcome, "welcome")
        self.center_book.AddPage(self.notebook, "editor")
        center_sizer.Add(self.center_book, 1, wx.EXPAND)
        self.center.SetSizer(center_sizer)
        self.notebook.Bind(aui.EVT_AUINOTEBOOK_PAGE_CLOSE, self._close_page)
        self.notebook.Bind(aui.EVT_AUINOTEBOOK_PAGE_CHANGED, self._page_changed)
        self.diagnostics = DiagnosticsPane(self, self._on_diagnostic)
        self.details = RuleDetailsPane(self, self._open_doc_item, self._apply_fix)
        self.command_pane = CommandBrowserPane(self, self._insert_command)
        self._view_panes = (("project", "pane.project"), ("diagnostics", "pane.diagnostics"),
                            ("details", "pane.details"), ("commands", "pane.commands"))
        self._aui.AddPane(self.project_tree, aui.AuiPaneInfo().Left().Name("project")
                          .Caption(i18n.text("pane.project")).BestSize(self.FromDIP(wx.Size(250, 480))))
        self._aui.AddPane(self.center, aui.AuiPaneInfo().CenterPane().Name("editor"))
        self._aui.AddPane(self.diagnostics, aui.AuiPaneInfo().Bottom().Name("diagnostics")
                          .Caption(i18n.text("pane.diagnostics")).BestSize(self.FromDIP(wx.Size(700, 230))))
        self._aui.AddPane(self.details, aui.AuiPaneInfo().Right().Name("details")
                          .Caption(i18n.text("pane.details")).BestSize(self.FromDIP(wx.Size(320, 420))))
        self._aui.AddPane(self.command_pane, aui.AuiPaneInfo().Left().Position(1).Name("commands")
                          .Caption(i18n.text("pane.commands")).BestSize(self.FromDIP(wx.Size(360, 480))).Hide())
        self._aui.Update()
        self.CreateStatusBar(4)
        self.SetStatusWidths([-3, -2, -1, -2])
        self.SetStatusText(i18n.text("status.ready"), 0)
        self.SetStatusText(i18n.text("status.context_empty"), 1)
        self.SetStatusText(i18n.text("status.cursor").format(line=1, column=1), 2)
        self._set_status_counts({"error": 0, "warning": 0, "info": 0})

    def _restore_layout(self):
        self.SetSize((self._config.ReadInt("width", self.FromDIP(1280)),
                      self._config.ReadInt("height", self.FromDIP(820))))
        x, y = self._config.ReadInt("x", -1), self._config.ReadInt("y", -1)
        if x >= 0 and y >= 0:
            self.SetPosition((x, y))
        self._language = self._config.Read("language", "en")
        i18n.set_language(self._language)
        self._recent = json.loads(self._config.Read("recent", "[]"))[:10]
        perspective = self._config.Read("perspective", "")
        if perspective:
            self._aui.LoadPerspective(perspective)
        self.welcome.set_recent(self._recent)

    def _on_close(self, event):
        self.cancel_lint()
        self.project_tree.cancel()
        self.diagnostics._save_widths()
        for editor in self._editors():
            editor.apply_theme(self._preferences["theme"])
        self._config.WriteInt("width", self.GetSize().width)
        self._config.WriteInt("height", self.GetSize().height)
        self._config.WriteInt("x", self.GetPosition().x)
        self._config.WriteInt("y", self.GetPosition().y)
        self._config.Write("language", self._language)
        self._config.Write("recent", json.dumps(self._recent))
        self._config.Write("perspective", self._aui.SavePerspective())
        write_preferences(self._config, self._preferences)
        self._aui.UnInit()
        event.Skip()

    def _open_file_dialog(self):
        wildcard = "Journal and script files|*.jou;*.wbjn;*.dat;*.inp;*.mac;*.py;*.ccl;*.pre;*.cse;*.tse|All files|*.*"
        with wx.FileDialog(self, i18n.text("dialog.open"), wildcard=wildcard) as dialog:
            if dialog.ShowModal() == wx.ID_OK:
                self.open_file(dialog.GetPath())

    def _open_folder_dialog(self):
        with wx.DirDialog(self, i18n.text("dialog.folder")) as dialog:
            if dialog.ShowModal() == wx.ID_OK:
                self.open_folder(dialog.GetPath())

    def open_dropped(self, paths):
        for raw in paths:
            path = Path(raw)
            self.open_folder(path) if path.is_dir() else self.open_file(path)

    def open_folder(self, folder: str | Path):
        self._root = Path(folder).resolve()
        self.project_tree.scan(self._root)
        self._remember(self._root)
        self.SetStatusText(f"{self._root.name} · {i18n.text('status.project')}", 1)

    def open_file(self, path: str | Path, content: str | None = None):
        file_path = Path(path).resolve()
        for index in range(self.notebook.GetPageCount()):
            editor = self.notebook.GetPage(index)
            if getattr(editor, "file_path", None) == file_path:
                self.notebook.SetSelection(index)
                self.center_book.SetSelection(1)
                self._update_context(editor)
                return
        try:
            text_value = file_path.read_text(encoding="utf-8-sig", errors="replace") if content is None else content
        except OSError as exc:
            wx.MessageBox(str(exc), i18n.text("dialog.open"), wx.OK | wx.ICON_ERROR, self)
            return
        editor = JournalEditor(self.notebook, on_change=lambda: self._schedule_auto_lint(editor),
                               on_cursor=self._cursor_changed,
                               on_font_size=self._font_size_changed,
                               font_size=self._preferences["font_size"],
                               theme=self._preferences["theme"])
        editor.file_path = file_path
        editor.SetText(text_value)
        outcome = detect(file_path.name, text_value)
        self._dialect = outcome.dialect if outcome.confidence else ""
        editor.dialect = self._dialect
        editor.configure_language(file_path.name, self._dialect)
        self.notebook.AddPage(editor, file_path.name, select=True)
        self.center_book.SetSelection(1)
        self._remember(file_path)
        self._update_context(editor)

    def _close_page(self, event):
        event.Skip()
        wx.CallAfter(self._sync_center)

    def _page_changed(self, event):
        event.Skip()
        wx.CallAfter(self._update_context, self._active_editor())

    def _sync_center(self):
        if self.notebook.GetPageCount() == 0:
            self.center_book.SetSelection(0)
            self._show_summary()
        else:
            self.center_book.SetSelection(1)

    def _editors(self):
        return [self.notebook.GetPage(index) for index in range(self.notebook.GetPageCount())]

    def _active_editor(self):
        page = self.notebook.GetCurrentPage()
        return page if isinstance(page, JournalEditor) else None

    def save_current(self):
        editor = self._active_editor()
        if not editor:
            return
        path = getattr(editor, "file_path", None)
        if path is None or str(path).startswith("<"):
            with wx.FileDialog(self, i18n.text("action.save"), wildcard="All files|*.*",
                               style=wx.FD_SAVE | wx.FD_OVERWRITE_PROMPT) as dialog:
                if dialog.ShowModal() != wx.ID_OK:
                    return
                path = Path(dialog.GetPath())
                editor.file_path = path
        try:
            path.write_text(editor.GetText(), encoding="utf-8", newline="")
        except OSError as exc:
            wx.MessageBox(str(exc), i18n.text("action.save"), wx.OK | wx.ICON_ERROR, self)
            return
        editor.SetSavePoint()
        self.notebook.SetPageText(self.notebook.GetSelection(), path.name)

    def find_text(self):
        editor = self._active_editor()
        if editor:
            with wx.TextEntryDialog(self, i18n.text("dialog.find"), i18n.text("action.find")) as dialog:
                if dialog.ShowModal() == wx.ID_OK:
                    position = editor.FindText(editor.GetCurrentPos(), editor.GetTextLength(), dialog.GetValue())
                    if position >= 0:
                        editor.SetSelection(position, position + len(dialog.GetValue()))

    def replace_text(self):
        editor = self._active_editor()
        if not editor:
            return
        with wx.TextEntryDialog(self, i18n.text("dialog.find"), i18n.text("action.replace")) as find:
            if find.ShowModal() != wx.ID_OK:
                return
            old = find.GetValue()
        with wx.TextEntryDialog(self, i18n.text("dialog.replace"), i18n.text("action.replace")) as replace:
            if replace.ShowModal() == wx.ID_OK and old:
                editor.SetText(editor.GetText().replace(old, replace.GetValue()))

    def goto_line(self):
        editor = self._active_editor()
        if editor:
            with wx.TextEntryDialog(self, i18n.text("dialog.goto"), i18n.text("action.goto")) as dialog:
                if dialog.ShowModal() == wx.ID_OK:
                    try:
                        editor.goto_line(int(dialog.GetValue()))
                    except ValueError:
                        return

    def _lint_targets(self, paths, cancel, current_path, current_text, options):
        files = []
        for path in paths:
            files.extend(collect_files([path]) if path.is_dir() else [path] if path.is_file() else [])
        requested = {Path(item) for item in paths}
        if current_path and current_path in requested and current_path not in files:
            files.append(current_path)
        output, total = [], max(1, len(files))
        for index, path in enumerate(files, 1):
            if cancel.is_set():
                break
            result = (lint_text(current_text, file_name=str(path), options=options)
                      if path == current_path else lint_file(path, options))
            output.extend(result.diagnostics)
            wx.CallAfter(self._update_progress, index, total, path.name)
        return output

    def lint_current(self):
        editor = self._active_editor()
        if editor and getattr(editor, "file_path", None):
            self._start_lint([editor.file_path])
        else:
            wx.MessageBox(i18n.text("message.no_document"), i18n.text("app.title"),
                          wx.OK | wx.ICON_INFORMATION, self)

    def lint_project(self):
        editor = self._active_editor()
        if editor and editor.file_path:
            self._start_lint([editor.file_path.parent])
        elif self._root:
            self._start_lint([self._root])
        else:
            self._open_folder_dialog()

    def _start_lint(self, paths):
        if getattr(self, "_lint_thread", None) and self._lint_thread.is_alive():
            return
        self._cancel = threading.Event()
        editor = self._active_editor()
        current_path = getattr(editor, "file_path", None) if editor else None
        current_text = editor.GetText() if editor else ""
        override = self.dialect_choice.GetValue()
        options = LintOptions(target_version=self.version_choice.GetValue(),
                              dialect_override=None if override == i18n.text("choice.auto") else override)
        self.SetStatusText(i18n.text("status.linting"), 0)

        def work():
            try:
                result = self._lint_targets([Path(path) for path in paths], self._cancel,
                                            current_path, current_text, options)
            except Exception as exc:
                wx.CallAfter(self._lint_failed, exc)
            else:
                wx.CallAfter(self._show_results, result, self._cancel.is_set())

        self._lint_thread = threading.Thread(target=work, daemon=True, name="ansys-lint")
        self._lint_thread.start()

    def _update_progress(self, current, total, name):
        self.SetStatusText(f"{i18n.text('status.linting')} · {current}/{total} · {name}", 0)

    def cancel_lint(self):
        self._cancel.set()
        self.project_tree.cancel()

    def _lint_failed(self, error):
        self.SetStatusText(i18n.text("message.lint_error"), 0)
        wx.MessageBox(str(error), i18n.text("message.lint_error"), wx.OK | wx.ICON_ERROR, self)

    def _show_results(self, diagnostics, cancelled=False):
        self._diagnostics = list(diagnostics)
        editor = self._active_editor()
        for page in self._editors():
            page.clear_diagnostics()
            current = Path(getattr(page, "file_path", "")).resolve()
            for item in diagnostics:
                if Path(getattr(item, "file_path", "")).resolve() == current:
                    page.mark_diagnostic(getattr(item, "line", 1), getattr(item, "column", 1) or 1,
                                         severity=_severity(item), message=getattr(item, "message", ""))
        self.diagnostics.set_diagnostics(diagnostics)
        self.project_tree.set_diagnostics(diagnostics)
        self._set_status_counts(self.diagnostics.counts())
        self.SetStatusText(i18n.text("status.cancelled") if cancelled else i18n.text("status.ready"), 0)
        if not self.diagnostics.selected():
            self._show_summary()
        if editor:
            self._update_context(editor)

    def run_lint_sync(self):
        editor = self._active_editor()
        if not editor:
            return []
        options = LintOptions(target_version=self.version_choice.GetValue() or "25.2")
        results = lint_text(editor.GetText(), file_name=str(editor.file_path), options=options).diagnostics
        self._show_results(results)
        return results

    def _on_diagnostic(self, item, activate=False):
        if not item:
            self._show_summary()
            return
        self.details.show_diagnostic(item)
        if activate:
            path = getattr(item, "file_path", "")
            if path:
                self.open_file(path)
                editor = self._active_editor()
                if editor:
                    editor.goto_line(getattr(item, "line", 1))

    def _open_doc_item(self, item):
        url = getattr(item, "source_url", "")
        if allowed_documentation_url(url):
            webbrowser.open(url)

    def _apply_fix(self, item, safe_fix):
        editor = self._active_editor()
        if not editor or not isinstance(safe_fix, dict):
            return
        replacement = safe_fix.get("replacement")
        if replacement is None or Path(getattr(item, "file_path", "")).resolve() != Path(editor.file_path):
            return
        line = max(0, int(safe_fix.get("line", 1)) - 1)
        start = editor.PositionFromLine(line) + max(0, int(safe_fix.get("start_column", 1)) - 1)
        end = editor.PositionFromLine(line) + max(0, int(safe_fix.get("end_column", 1)) - 1)
        editor.SetTargetStart(start)
        editor.SetTargetEnd(max(start, end))
        editor.ReplaceTarget(str(replacement))

    def _remember(self, path):
        self._recent = [str(path)] + [item for item in self._recent if item != str(path)]
        self._recent = self._recent[:10]
        self.welcome.set_recent(self._recent)
        self._refresh_recent_menu()

    def _refresh_recent_menu(self):
        if not hasattr(self, "recent_menu"):
            return
        for item in self.recent_menu.GetMenuItems():
            self.recent_menu.Delete(item.GetId())
        for raw in self._recent:
            ident = wx.NewIdRef()
            self.recent_menu.Append(ident, Path(raw).name)
            self.Bind(wx.EVT_MENU, lambda _event, value=raw: self.open_file(value), id=ident)

    def _schedule_auto_lint(self, editor):
        if self._auto_lint and getattr(editor, "file_path", None):
            if hasattr(self, "_auto_timer"):
                self._auto_timer.Stop()
            self._auto_timer = wx.CallLater(self._preferences["debounce_ms"],
                                            lambda: self._start_lint([editor.file_path]))

    def toggle_auto_lint(self):
        self._auto_lint = not self._auto_lint
        self._preferences["auto_lint"] = self._auto_lint

    def command_browser(self):
        registry = Path(__file__).resolve().parents[1] / "data" / "command_registry.json"

        def load():
            try:
                commands = json.loads(registry.read_text(encoding="utf-8")).get("commands", [])
            except (OSError, ValueError) as exc:
                wx.CallAfter(self._lint_failed, exc)
            else:
                wx.CallAfter(self._commands_loaded, commands)

        threading.Thread(target=load, daemon=True, name="ansys-command-catalog").start()

    def _commands_loaded(self, commands):
        self.command_pane.set_commands(commands)
        self.toggle_pane("commands", True)

    def _insert_command(self, command):
        editor = self._active_editor()
        if editor:
            editor.AddText(command)
            editor.SetFocus()

    def new_from_template(self):
        directory = Path(__file__).resolve().parents[1] / "templates"
        templates = sorted(directory.glob("*.tpl"))
        if not templates:
            return
        dialog = TemplateGalleryDialog(self, templates)
        if dialog.ShowModal() == wx.ID_OK and dialog.selected_template():
            path, content = dialog.selected_template()
            self.open_file(Path(f"untitled-{path.stem}.jou"), content)
        dialog.Destroy()




def _severity(item):
    value = getattr(item, "severity", "info")
    return getattr(value, "value", value)
