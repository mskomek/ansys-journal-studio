from pathlib import Path
from threading import Event

import pytest

wx = pytest.importorskip("wx")

from ansys_journal_studio.gui.frame import AnsysFrame  # noqa: E402
from ansys_journal_studio.core.ansys_lint.model import LintOptions  # noqa: E402


@pytest.fixture
def frame(monkeypatch):
    app = wx.GetApp() or wx.App(False)
    window = AnsysFrame()
    yield window
    monkeypatch.setattr(window, "_can_close_document", lambda editor: True)
    window.Close()
    app.Yield()


def test_new_documents_are_distinct_and_unsaved(frame):
    first = frame.new_document()
    second = frame.new_document()
    assert first.file_path is second.file_path is None
    assert first.document_name != second.document_name
    assert frame.notebook.GetPageCount() == 2
    first.AddText("/file/read-case")
    assert first.GetModify()
    assert "*" in frame.notebook.GetPageText(0)
    assert all(first.document_name not in path for path in frame._recent)
    results = frame._lint_targets([Path(first.document_name)], Event(),
                                  Path(first.document_name), first.GetText(),
                                  LintOptions())
    assert isinstance(results, list)


def test_save_cancel_failure_and_success(frame, monkeypatch, tmp_path):
    editor = frame.new_document()
    editor.AddText("example")
    destination = tmp_path / "missing" / "journal.jou"

    class Dialog:
        result = wx.ID_CANCEL

        def __init__(self, *args, **kwargs):
            pass

        def __enter__(self):
            return self

        def __exit__(self, *args):
            pass

        def ShowModal(self):
            return self.result

        def GetPath(self):
            return str(destination)

    monkeypatch.setattr(wx, "FileDialog", Dialog)
    monkeypatch.setattr(wx, "MessageBox", lambda *args: wx.OK)
    assert not frame.save_current()
    assert editor.file_path is None and editor.GetModify()
    Dialog.result = wx.ID_OK
    assert not frame.save_current()
    assert editor.file_path is None and editor.GetModify()
    destination = tmp_path / "journal.jou"
    assert frame.save_current()
    assert destination.read_text() == "example"
    assert editor.file_path == destination.resolve() and not editor.GetModify()


def test_close_decision_vetoes_on_cancel(frame, monkeypatch):
    editor = frame.new_document()
    editor.AddText("unsaved")

    class Dialog:
        def __init__(self, *args):
            pass

        def __enter__(self):
            return self

        def __exit__(self, *args):
            pass

        def SetYesNoCancelLabels(self, *args):
            pass

        def ShowModal(self):
            return wx.ID_CANCEL

    monkeypatch.setattr(wx, "MessageDialog", Dialog)
    assert not frame._can_close_document(editor)
