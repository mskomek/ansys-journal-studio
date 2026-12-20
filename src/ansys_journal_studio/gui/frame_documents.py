"""Document creation, saving and close decisions for the workbench."""

from pathlib import Path

import wx

from ansys_journal_studio.core.ansys_lint.detection import detect
from . import i18n
from .editor import JournalEditor
from .document_dialects import canonical_dialect


class FrameDocumentsMixin:
    def new_document(self, content="", name=None, dialect_override=None):
        self._document_sequence = getattr(self, "_document_sequence", 0) + 1
        dialect = self.dialect_choice.GetValue()
        if dialect == i18n.text("choice.auto"):
            dialect = {"Fluent": "fluent", "MAPDL": "mapdl", "Workbench": "workbench",
                       "CFX": "ccl", "CFD-Post": "cfd-post-session", "ICEM": "icem-replay-tcl",
                       "TurboGrid": "turbo-grid-session",
                       "System Coupling": "sysc-python", "AEDT": "aedt-python", "AQWA": "aqwa-input"}.get(
                           self.product_choice.GetValue(), "")
        if dialect_override:
            dialect = dialect_override
        dialect = canonical_dialect(dialect)
        extensions = {"fluent": ".jou", "mapdl": ".inp", "ccl": ".ccl",
                      "workbench": ".wbjn", "mechanical-python": ".py", "spaceclaim-python": ".py",
                      "sysc-python": ".py", "aedt-python": ".py", "aqwa-input": ".txt", "cfd-post-session": ".cse",
                      "cfx-pre-session": ".pre", "icem-replay-tcl": ".rpl", "turbo-grid-session": ".tse"}
        filename = name or f"Untitled-{self._document_sequence}{extensions.get(dialect, '.txt')}"
        used = {editor.document_name for editor in self._editors()}
        while filename in used:
            self._document_sequence += 1
            filename = f"Untitled-{self._document_sequence}{extensions.get(dialect, '.txt')}"
        if content and name:
            outcome = detect(name, content)
            dialect = outcome.dialect if outcome.confidence else dialect
        return self._add_document(None, filename, content, dialect, fresh=True)

    def open_file(self, path, content=None):
        file_path = Path(path).resolve()
        for index, editor in enumerate(self._editors()):
            if editor.file_path == file_path:
                self.notebook.SetSelection(index)
                self.center_book.SetSelection(1)
                self._update_context(editor)
                return
        try:
            text = file_path.read_text(encoding="utf-8-sig", errors="replace") if content is None else content
        except OSError as exc:
            wx.MessageBox(str(exc), i18n.text("dialog.open"), wx.OK | wx.ICON_ERROR, self)
            return
        outcome = detect(file_path.name, text)
        dialect = outcome.dialect if outcome.confidence else ""
        self._add_document(file_path, file_path.name, text, dialect)
        self._remember(file_path)

    def _add_document(self, path, name, text, dialect, fresh=False):
        editor = JournalEditor(self.notebook, on_change=lambda: self._document_changed(editor),
                               on_cursor=self._cursor_changed,
                               on_font_size=self._font_size_changed,
                               font_size=self._preferences["font_size"],
                               theme=self._preferences["theme"])
        editor.file_path = path
        editor.document_name = name
        editor.dialect = dialect
        editor.version_id = self.version_choice.GetValue()
        editor.SetText(text)
        editor.EmptyUndoBuffer()
        if not fresh or not text:
            editor.SetSavePoint()
        editor.configure_language(name, dialect)
        self._dialect = dialect
        self.notebook.AddPage(editor, name, select=True)
        self.center_book.SetSelection(1)
        self._update_document_title(editor)
        self._update_context(editor)
        return editor

    def _document_changed(self, editor):
        self._update_document_title(editor)
        self._schedule_auto_lint(editor)

    def _update_document_title(self, editor):
        if not hasattr(editor, "document_name"):
            return
        index = self.notebook.GetPageIndex(editor)
        if index != wx.NOT_FOUND:
            title = editor.document_name + (" *" if editor.GetModify() else "")
            self.notebook.SetPageText(index, title)

    def save_current(self):
        editor = self._active_editor()
        return self.save_document(editor) if editor else False

    def save_as(self):
        editor = self._active_editor()
        return self.save_document(editor, save_as=True) if editor else False

    def save_document(self, editor, save_as=False):
        path = None if save_as else editor.file_path
        if path is None:
            extension = Path(editor.document_name).suffix
            with wx.FileDialog(self, i18n.text("action.save"), defaultFile=editor.document_name,
                               style=wx.FD_SAVE | wx.FD_OVERWRITE_PROMPT) as dialog:
                if dialog.ShowModal() != wx.ID_OK:
                    return False
                path = Path(dialog.GetPath())
            if not path.suffix:
                path = path.with_suffix(extension)
                if path.exists() and wx.MessageBox(
                    i18n.text("message.overwrite").format(name=path.name), i18n.text("action.save"),
                    wx.YES_NO | wx.NO_DEFAULT | wx.ICON_WARNING, self
                ) != wx.YES:
                    return False
            if any(other is not editor and other.file_path == path.resolve()
                   for other in self._editors()):
                wx.MessageBox(i18n.text("message.already_open"), i18n.text("action.save"),
                              wx.OK | wx.ICON_WARNING, self)
                return False
        try:
            path.write_text(editor.GetText(), encoding="utf-8", newline="")
        except OSError as exc:
            wx.MessageBox(str(exc), i18n.text("action.save"), wx.OK | wx.ICON_ERROR, self)
            return False
        editor.file_path = path.resolve()
        editor.document_name = path.name
        editor.SetSavePoint()
        self._update_document_title(editor)
        self._remember(editor.file_path)
        return True

    def _can_close_document(self, editor):
        if not editor.GetModify():
            return True
        with wx.MessageDialog(self, i18n.text("message.save_changes").format(
                name=editor.document_name), i18n.text("action.save"),
                wx.YES_NO | wx.CANCEL | wx.ICON_QUESTION) as dialog:
            dialog.SetYesNoCancelLabels(i18n.text("action.save"), i18n.text("action.discard"),
                                        i18n.text("action.cancel_close"))
            answer = dialog.ShowModal()
        if answer == wx.ID_YES:
            return self.save_document(editor)
        return answer == wx.ID_NO

    def _close_page(self, event):
        index = event.GetSelection()
        if index >= 0 and not self._can_close_document(self.notebook.GetPage(index)):
            event.Veto()
            return
        event.Skip()
        wx.CallAfter(self._sync_center)
