"""Exercise insertion with shipped records without invoking ANSYS."""

import pytest

wx = pytest.importorskip("wx")

from ansys_journal_studio.core.commands.packs import load_pack  # noqa: E402
from ansys_journal_studio.core.commands.packs import load_catalog  # noqa: E402
from ansys_journal_studio.core.commands.render import render_command  # noqa: E402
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


@pytest.mark.parametrize("command_path", ["SAVE", "RESUME"])
@pytest.mark.parametrize("edit", [False, True])
def test_mapdl_save_resume_insert_and_undo(wx_session, monkeypatch, tmp_path,
                                          command_path, edit):
    command = next(row for row in load_pack("mechanical-apdl", "25.2")["commands"]
                   if row["command_path"] == command_path)
    values = {"Fname": r"D:\run files\model", "Ext": "db"}
    if command_path == "RESUME":
        values["KNOPLOT"] = 1
    expected = render_command(command, values)
    assert expected.ready
    dialog_type = command_insertion.CommandEditDialog

    class ValueDialog(dialog_type):
        def ShowModal(self):
            for name, value in values.items():
                _parameter, _panel, use, control, choices = self.fields[name]
                use.SetValue(True)
                if choices is None:
                    control.ChangeValue(str(value))
                else:
                    control.SetSelection(next(i for i, choice in enumerate(choices)
                                              if choice == value))
            self._refresh()
            assert self.preview.GetValue() == expected.text
            assert self.insert.IsEnabled()
            self.result_text = self._result.text
            return wx.ID_OK

    monkeypatch.setattr(command_insertion, "CommandEditDialog", ValueDialog)
    config = wx.Config("W05MapdlFiles", localFilename=str(tmp_path / f"{command_path}-{edit}.ini"))
    frame = AnsysFrame(config=config)
    try:
        frame.version_choice.SetValue("25.2")
        editor = frame.new_document(dialect_override="mapdl")
        frame._insert_command(command, edit=edit)
        assert editor.GetText() == expected.text
        editor.Undo()
        assert editor.GetText() == ""
    finally:
        editor.SetSavePoint()
        frame.Close()
        wx_session.Yield()


def test_shipped_default_renderable_commands_insert_and_edit(wx_session, monkeypatch, tmp_path):
    commands, _workflows = load_catalog()
    ready = [row for row in commands
             if row["parameter_status"] == "complete" and render_command(row).ready]
    assert len(ready) == 74
    dialects = {
        ("aedt", "python"): "aedt-python",
        ("cfd-post", "cfd-post"): "cfd-post-session",
        ("fluent", "tui"): "fluent",
        ("icem", "icem-tcl"): "icem-replay-tcl",
        ("mechanical", "python"): "mechanical-python",
        ("mechanical-apdl", "apdl"): "mapdl",
        ("turbo-grid", "turbo-grid-ccl"): "turbo-grid-session",
        ("workbench", "python"): "workbench",
    }
    grouped = {}
    for command in ready:
        grouped.setdefault((command["product_id"], command["version_id"], command["language"]), []).append(
            command
        )

    dialog_type = command_insertion.CommandEditDialog

    class PreviewDialog(dialog_type):
        def ShowModal(self):
            expected = render_command(self.command)
            assert expected.ready
            assert self.preview.GetValue() == expected.text
            assert self.insert.IsEnabled()
            self.result_text = self._result.text
            return wx.ID_OK

    monkeypatch.setattr(command_insertion, "CommandEditDialog", PreviewDialog)
    for group_index, ((product, release, language), records) in enumerate(sorted(grouped.items())):
        config = wx.Config("W05Shipped", localFilename=str(tmp_path / f"config-{group_index}.ini"))
        frame = AnsysFrame(config=config)
        try:
            frame.version_choice.SetValue(release)
            editor = frame.new_document(dialect_override=dialects[(product, language)])
            for command in records:
                expected = render_command(command).text
                frame._insert_command(command, edit=False)
                assert editor.GetText() == expected, command["command_id"]
                editor.Undo()
                assert editor.GetText() == "", command["command_id"]

                frame._insert_command(command, edit=True)
                assert editor.GetText() == expected, command["command_id"]
                editor.Undo()
                assert editor.GetText() == "", command["command_id"]
        finally:
            frame.Close()
            wx_session.Yield()


@pytest.mark.parametrize("edit", [False, True])
def test_shipped_invalid_value_keeps_insert_blocked(wx_session, monkeypatch, tmp_path, edit):
    command = next(row for row in load_pack("mechanical-apdl", "25.2")["commands"]
                   if row["command_path"] == "A" and row["parameter_status"] == "complete")
    dialog_type = command_insertion.CommandEditDialog

    class InvalidDialog(dialog_type):
        def ShowModal(self):
            parameter, _panel, use, control, _choices = self.fields["P1"]
            assert parameter["type"] == "integer"
            use.SetValue(True)
            control.ChangeValue("not-an-integer")
            self._refresh()
            assert not self.insert.IsEnabled()
            assert "P1:" in self.preview.GetValue()
            return wx.ID_CANCEL

    monkeypatch.setattr(command_insertion, "CommandEditDialog", InvalidDialog)
    config = wx.Config("W05Invalid", localFilename=str(tmp_path / f"invalid-{edit}.ini"))
    frame = AnsysFrame(config=config)
    try:
        frame.version_choice.SetValue(command["version_id"])
        editor = frame.new_document(dialect_override="mapdl")
        frame._insert_command(command, edit=edit)
        assert editor.GetText() == ""
    finally:
        frame.Close()
        wx_session.Yield()


@pytest.mark.parametrize("edit", [False, True])
def test_shipped_icem_signature_accepts_explicit_value(wx_session, monkeypatch, tmp_path, edit):
    command = next(row for row in load_pack("icem", "25.2")["commands"]
                   if row["command_path"] == "ic_geo_new_family")
    dialog_type = command_insertion.CommandEditDialog
    expected = render_command(command, {"name": "testfamily"})

    class ValueDialog(dialog_type):
        def ShowModal(self):
            _parameter, _panel, use, control, _choices = self.fields["name"]
            use.SetValue(True)
            control.ChangeValue("testfamily")
            self._refresh()
            assert self.preview.GetValue() == expected.text
            assert self.insert.IsEnabled()
            self.result_text = self._result.text
            return wx.ID_OK

    monkeypatch.setattr(command_insertion, "CommandEditDialog", ValueDialog)
    config = wx.Config("W05ICEM", localFilename=str(tmp_path / f"icem-{edit}.ini"))
    frame = AnsysFrame(config=config)
    try:
        frame.version_choice.SetValue(command["version_id"])
        editor = frame.new_document(dialect_override="icem-replay-tcl")
        frame._insert_command(command, edit=edit)
        assert editor.GetText() == expected.text
        editor.Undo()
        assert editor.GetText() == ""
    finally:
        frame.Close()
        wx_session.Yield()


@pytest.mark.parametrize("edit", [False, True])
def test_shipped_fluent_solve_initialize_example_has_live_preview(
    wx_session, monkeypatch, tmp_path, edit
):
    command = next(row for row in load_pack("fluent", "25.2")["commands"]
                   if row["command_path"] == "/solve/initialize/hyb-initialization")
    dialog_type = command_insertion.CommandEditDialog
    expected = render_command(command)
    assert expected.ready and expected.warnings

    class ExampleDialog(dialog_type):
        def ShowModal(self):
            assert self.preview.GetValue().startswith(expected.text)
            assert self.insert.IsEnabled()
            self.result_text = self._result.text
            return wx.ID_OK

    monkeypatch.setattr(command_insertion, "CommandEditDialog", ExampleDialog)
    config = wx.Config("W05FluentExample", localFilename=str(tmp_path / f"fluent-{edit}.ini"))
    frame = AnsysFrame(config=config)
    try:
        frame.version_choice.SetValue(command["version_id"])
        editor = frame.new_document(dialect_override="fluent")
        frame._insert_command(command, edit=edit)
        assert editor.GetText() == expected.text
        editor.Undo()
        assert editor.GetText() == ""
    finally:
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
