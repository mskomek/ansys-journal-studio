"""Exercise insertion with shipped records without invoking ANSYS."""

import pytest

wx = pytest.importorskip("wx")

from ansys_journal_studio.core.commands.packs import load_pack  # noqa: E402
from ansys_journal_studio.gui import command_insertion  # noqa: E402
from ansys_journal_studio.gui.command_edit_model import draft_comment  # noqa: E402
from ansys_journal_studio.gui.frame import AnsysFrame  # noqa: E402


@pytest.fixture(scope="module")
def shipped_records():
    return [
        next(row for row in load_pack(product, "25.2")["commands"]
             if row["verification_status"] == "unknown" and row["parameter_status"] == "unknown")
        for product in ("fluent", "mechanical-apdl")
    ]


@pytest.mark.parametrize("index", [0, 1])
@pytest.mark.parametrize("edit", [False, True])
def test_unverified_shipped_record_can_only_insert_draft(wx_session, monkeypatch,
                                                        shipped_records, index, edit):
    record = shipped_records[index]
    seen = []
    dialog_type = command_insertion.CommandEditDialog

    class DraftDialog(dialog_type):
        def ShowModal(self):
            assert not self.insert.IsEnabled()
            assert self.draft.IsEnabled()
            self.result_text = draft_comment(self.command)
            seen.append(self.result_text)
            return wx.ID_OK

    monkeypatch.setattr(command_insertion, "CommandEditDialog", DraftDialog)
    frame = AnsysFrame()
    editor = frame.new_document(dialect_override="fluent" if index == 0 else "mapdl")
    try:
        frame._insert_command(record, edit=edit)
        assert len(seen) == 1
        assert editor.GetText() == seen[0]
        assert "Unverified command:" in editor.GetText()
        editor.Undo()
        assert editor.GetText() == ""
    finally:
        editor.SetSavePoint()
        frame.Close()
        wx_session.Yield()


@pytest.mark.parametrize("edit", [False, True])
def test_aqwa_record_insertion_and_undo(wx_session, monkeypatch, edit):
    record = load_pack("aqwa", "25.2")["commands"][0]
    dialog_type = command_insertion.CommandEditDialog

    class EndDialog(dialog_type):
        def ShowModal(self):
            assert not self.insert.IsEnabled()
            self.fields["End"][2].SetValue(True)
            self.fields["End"][3].SetSelection(1)
            self._refresh()
            assert self.insert.IsEnabled()
            self.result_text = self._result.text
            return wx.ID_OK

    monkeypatch.setattr(command_insertion, "CommandEditDialog", EndDialog)
    frame = AnsysFrame()
    editor = frame.new_document(dialect_override="aqwa-input")
    try:
        frame._insert_command(record, edit=edit)
        assert editor.GetText()[1:4] == "END"
        assert editor.GetText()[6:10] == "DPTH"
        editor.Undo()
        assert editor.GetText() == ""
    finally:
        editor.SetSavePoint()
        frame.Close()
        wx_session.Yield()


def test_reopen_aqwa_record(wx_session, tmp_path):
    from ansys_journal_studio.core.commands.render import render_command

    record = load_pack("aqwa", "25.2")["commands"][0]
    result = render_command(record, {"End": True})
    path = tmp_path / "input.txt"
    path.write_text(result.text, encoding="utf-8")
    frame = AnsysFrame()
    try:
        frame.open_file(path)
        editor = frame._active_editor()
        assert editor.dialect == "aqwa-input"
        assert frame.product_choice.GetValue() == "AQWA"
        assert editor.GetText() == result.text
    finally:
        frame.Close()
        wx_session.Yield()


@pytest.mark.parametrize("reopen", [False, True])
def test_mechanical_insertion_uses_detected_dialect(wx_session, tmp_path, reopen):
    record = next(row for row in load_pack("mechanical", "25.2")["commands"]
                  if row["command_path"] == "Model.Mesh.GenerateMesh")
    frame = AnsysFrame()
    try:
        if reopen:
            path = tmp_path / "mechanical.py"
            path.write_text("Model.AddStaticStructuralAnalysis()\n", encoding="utf-8")
            frame.open_file(path)
            editor = frame._active_editor()
            editor.GotoPos(editor.GetTextLength())
        else:
            editor = frame.new_document(dialect_override="mechanical")
        assert editor.dialect == "mechanical-python"
        assert frame.product_choice.GetValue() == "Mechanical"
        frame._insert_command(record, edit=False)
        assert editor.GetText().endswith("Model.Mesh.GenerateMesh()\n")
        editor.Undo()
        assert "GenerateMesh" not in editor.GetText()
        editor.SetSavePoint()
    finally:
        frame.Close()
        wx_session.Yield()


@pytest.mark.parametrize("edit", [False, True])
def test_fluent_inline_example_requires_review(wx_session, monkeypatch, edit):
    record = next(row for row in load_pack("fluent", "25.2")["commands"]
                  if row["command_path"] == "/solve/iterate")
    dialog_type = command_insertion.CommandEditDialog

    class ExampleDialog(dialog_type):
        def ShowModal(self):
            assert not self.insert.IsEnabled()
            self.fields["Iterations"][2].SetValue(True)
            self.fields["Iterations"][3].SetValue("10")
            self._refresh()
            assert self.insert.IsEnabled()
            self.result_text = self._result.text
            return wx.ID_OK

    monkeypatch.setattr(command_insertion, "CommandEditDialog", ExampleDialog)
    frame = AnsysFrame()
    editor = frame.new_document(dialect_override="fluent")
    try:
        frame._insert_command(record, edit=edit)
        assert editor.GetText() == "/solve/iterate 10\n"
        editor.Undo()
        assert editor.GetText() == ""
    finally:
        editor.SetSavePoint()
        frame.Close()
        wx_session.Yield()
