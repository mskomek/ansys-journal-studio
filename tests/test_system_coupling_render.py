import ast
from copy import deepcopy

from ansys_journal_studio.core.commands.packs import load_pack
from ansys_journal_studio.core.commands.render import render_command


def command():
    return next(row for row in load_pack("system-coupling", "25.2")["commands"]
                if row["command_path"] == "AddAerodampingDataTransfers")


def test_keyword_arguments_and_documented_omission():
    row = command()
    assert not render_command(row).ready
    result = render_command(row, {"Interface": "Interface-1"})
    assert result.ready and result.provenance["ModeShapes"] == "omitted"
    assert result.text == "AddAerodampingDataTransfers(Interface='Interface-1')\n"
    result = render_command(row, {"Interface": "Interface-1", "ModeShapes": ["a", "b"]})
    assert result.ready
    call = ast.parse(result.text).body[0].value
    assert [kw.arg for kw in call.keywords] == ["Interface", "ModeShapes"]
    assert not render_command(row, {"Interface": "Interface-1", "ModeShapes": [1]}).ready


def test_keyword_renderer_requires_scoped_evidence():
    row = deepcopy(command())
    row["product_id"] = "other"
    assert not render_command(row, {"Interface": "x"}).ready
    row = deepcopy(command())
    row["field_evidence"] = [e for e in row["field_evidence"]
                             if e["field"] != "parameters.ModeShapes.omission"]
    assert not render_command(row, {"Interface": "x"}).ready


def test_native_insert_with_edit(wx_session, monkeypatch):
    import pytest
    wx = pytest.importorskip("wx")
    from ansys_journal_studio.gui import command_insertion
    from ansys_journal_studio.gui.frame import AnsysFrame

    base = command_insertion.CommandEditDialog

    class FilledDialog(base):
        def ShowModal(self):
            _, _, use, control, _ = self.fields["Interface"]
            use.SetValue(True)
            control.SetValue("Interface-1")
            self._refresh()
            assert self.insert.IsEnabled()
            self.result_text = self._result.text
            return wx.ID_OK

    monkeypatch.setattr(command_insertion, "CommandEditDialog", FilledDialog)
    frame = AnsysFrame()
    editor = frame.new_document(dialect_override="sysc-python")
    try:
        frame._insert_command(command(), edit=True)
        assert editor.GetText() == "AddAerodampingDataTransfers(Interface='Interface-1')\n"
    finally:
        editor.SetSavePoint()
        frame.Close()
        wx_session.Yield()
