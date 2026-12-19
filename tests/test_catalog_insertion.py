"""Exercise insertion with shipped records without invoking ANSYS."""

import pytest

wx = pytest.importorskip("wx")

from ansys_journal_studio.core.commands.packs import available_packs, load_pack  # noqa: E402
from ansys_journal_studio.gui import command_insertion  # noqa: E402
from ansys_journal_studio.gui.command_edit_model import draft_comment  # noqa: E402
from ansys_journal_studio.gui.frame import AnsysFrame  # noqa: E402


@pytest.fixture(scope="module")
def shipped_records():
    packs = [load_pack(product, release) for product, release in available_packs()]
    return [pack["commands"][0] for pack in packs if pack["commands"]]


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
