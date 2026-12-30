"""Focused tests for stock-default + custom-value parameter editing ergonomics."""

import pytest

from ansys_journal_studio.core.commands.packs import load_pack
from ansys_journal_studio.core.commands.render import render_command
from ansys_journal_studio.gui import i18n
from ansys_journal_studio.gui.command_edit_model import (
    build_custom_command_line,
    render_with_custom_values,
    supports_custom_args,
    validate_custom_value,
)


def _enum_and_bool_command(*, language="apdl", product_id="mechanical-apdl", path="NSEL"):
    fields = [
        "command_path",
        "kind",
        "parameter_status",
        "prompts",
        "parameters.Type.type",
        "parameters.Type.default",
        "parameters.Flag.type",
        "parameters.Flag.default",
    ]
    parameters = [
        {
            "name": "Type",
            "type": "enum",
            "required": True,
            "choices": ["S", "R", "A", "U"],
            "default": {"kind": "literal", "value": "S"},
        },
    ]
    prompts = [{"id": "Type", "parameter": "Type"}]
    if language == "tui":
        parameters.append(
            {
                "name": "Flag",
                "type": "boolean",
                "required": False,
                "default": {"kind": "literal", "value": True},
            }
        )
        prompts[0]["next"] = "Flag"
        prompts.append({"id": "Flag", "parameter": "Flag"})
    else:
        fields = [f for f in fields if not f.startswith("parameters.Flag")]
    return {
        "command_id": f"fixture.custom.{language}",
        "product_id": product_id,
        "version_id": "25.2",
        "mode_scope": "test",
        "language": language,
        "command_path": path,
        "kind": "executable",
        "parameter_status": "complete",
        "verification_status": "documented",
        "parameters": parameters,
        "prompts": prompts,
        "prompt_start": "Type",
        "sources": [{"source_id": "test", "url": "https://example.org", "release": "test"}],
        "field_evidence": [
            {"field": field, "source_id": "test", "level": "documented", "locator": "fixture"}
            for field in fields
        ],
    }


def test_build_custom_command_line_tui_and_apdl():
    tui_cmd = {"command_path": "/file/read-case", "language": "tui", "parameter_status": "unknown"}
    apdl_cmd = {"command_path": "*CFOPEN", "language": "apdl", "parameter_status": "unknown"}

    assert supports_custom_args(tui_cmd)
    assert supports_custom_args(apdl_cmd)
    assert not supports_custom_args({**tui_cmd, "parameter_status": "complete"})

    assert build_custom_command_line(tui_cmd, "") == ("", "")
    assert build_custom_command_line(tui_cmd, "   ") == ("", "")
    assert build_custom_command_line(tui_cmd, '"case.cas.h5"') == ('/file/read-case "case.cas.h5"\n', "")
    assert build_custom_command_line(tui_cmd, "  200  ") == ("/file/read-case 200\n", "")

    assert build_custom_command_line(apdl_cmd, "") == ("", "")
    assert build_custom_command_line(apdl_cmd, "results,txt") == ("*CFOPEN,results,txt\n", "")

    for bad in ("arg\n/exit", "arg\r/exit", "arg\x00bad", "arg\x1fbad"):
        text, error = build_custom_command_line(tui_cmd, bad)
        assert text == ""
        assert error

    text, error = build_custom_command_line({"command_path": "/bad\npath", "language": "tui"}, "1")
    assert text == ""
    assert error


def test_render_with_custom_values_preserves_strict_core_render():
    apdl_cmd = _enum_and_bool_command(language="apdl", product_id="mechanical-apdl", path="NSEL")
    assert not render_command(apdl_cmd, {"Type": "%MY_VAR%"}).ready

    stock = render_with_custom_values(apdl_cmd, {"Type": "R"}, set())
    assert stock.ready
    assert stock.text == "NSEL,R\n"

    custom = render_with_custom_values(apdl_cmd, {"Type": "%MY_VAR%"}, {"Type"})
    assert custom.ready
    assert custom.text == "NSEL,%MY_VAR%\n"
    assert custom.provenance["Type"] == "custom"
    assert any("custom value" in warning for warning in custom.warnings)

    tui_cmd = _enum_and_bool_command(language="tui", product_id="fluent", path="/define/model")
    tui_custom = render_with_custom_values(tui_cmd, {"Type": "my-custom-zone", "Flag": False}, {"Type"})
    assert tui_custom.ready
    assert tui_custom.text == "/define/model my-custom-zone no\n"

    bad = render_with_custom_values(apdl_cmd, {"Type": "A\n/EXIT"}, {"Type"})
    assert not bad.ready
    assert validate_custom_value("bad\x00val") is not None
    assert validate_custom_value("   ") is not None


def test_custom_value_locale_keys_en_tr_parity():
    assert set(i18n.catalog("en")) == set(i18n.catalog("tr"))
    for key in (
        "edit.status_custom_value",
        "edit.custom_args_label",
        "edit.custom_args_hint_tui",
        "edit.custom_args_hint_apdl",
        "edit.status_custom_args",
        "edit.custom_args_warning",
    ):
        assert key in i18n.catalog("en")
        assert key in i18n.catalog("tr")


def test_dialog_enum_combobox_stock_and_custom_values(wx_session):
    wx = pytest.importorskip("wx")
    from ansys_journal_studio.gui.command_edit_dialog import CommandEditDialog
    from ansys_journal_studio.gui.frame import AnsysFrame

    i18n.set_language("en")
    cmd = _enum_and_bool_command(language="tui", product_id="fluent", path="/define/model")
    frame = AnsysFrame()
    dialog = CommandEditDialog(frame, cmd)
    try:
        _param_e, _panel_e, use_e, ctrl_e, choices_e = dialog.fields["Type"]
        _param_b, _panel_b, _use_b, ctrl_b, _choices_b = dialog.fields["Flag"]
        assert isinstance(ctrl_e, wx.ComboBox)
        assert isinstance(ctrl_b, wx.Choice)
        assert choices_e == ["S", "R", "A", "U"]
        assert ctrl_e.GetValue() == "S"
        assert dialog.preview.GetValue() == "/define/model S yes\n"

        # Stock choice selection
        use_e.SetValue(True)
        ctrl_e.SetSelection(2)
        dialog._refresh()
        assert dialog.insert.IsEnabled()
        assert dialog.preview.GetValue() == "/define/model A yes\n"
        assert dialog.status_label.GetLabel() != i18n.text("edit.status_custom_value")

        # Custom value typing
        ctrl_e.ChangeValue("%MY_MODEL%")
        dialog._refresh()
        assert dialog.insert.IsEnabled()
        assert dialog.copy_button.IsEnabled()
        assert dialog.preview.GetValue() == "/define/model %MY_MODEL% yes\n"
        assert dialog.status_label.GetLabel() == i18n.text("edit.status_custom_value")

        # Unsafe custom value disables insert
        ctrl_e.ChangeValue("bad\n/exit")
        dialog._refresh()
        assert not dialog.insert.IsEnabled()
        assert not dialog.copy_button.IsEnabled()

        # Reset restores stock selection
        dialog._reset()
        assert not use_e.GetValue()
        assert ctrl_e.GetValue() == "S"
        assert dialog.insert.IsEnabled()
        assert dialog.preview.GetValue() == "/define/model S yes\n"
    finally:
        dialog.Destroy()
        frame.Close()
        wx_session.Yield()


def test_dialog_unknown_fluent_tui_custom_args_and_reset(wx_session):
    pytest.importorskip("wx")
    from ansys_journal_studio.gui.command_edit_dialog import CommandEditDialog
    from ansys_journal_studio.gui.frame import AnsysFrame

    i18n.set_language("en")
    unknown_tui = next(
        row
        for row in load_pack("fluent", "25.2")["commands"]
        if row["verification_status"] == "unknown" and row["parameter_status"] == "unknown"
    )
    frame = AnsysFrame()
    dialog = CommandEditDialog(frame, unknown_tui)
    try:
        assert dialog.custom_args is not None
        assert dialog.custom_args.GetValue() == ""
        assert not dialog.insert.IsEnabled()
        assert not dialog.copy_button.IsEnabled()
        assert dialog.draft.IsEnabled()

        # Typing valid custom arguments enables insert and renders live preview
        dialog.custom_args.ChangeValue('"case.cas.h5"')
        dialog._refresh()
        expected = f'{unknown_tui["command_path"]} "case.cas.h5"\n'
        assert dialog.insert.IsEnabled()
        assert dialog.copy_button.IsEnabled()
        assert dialog.preview.GetValue() == expected
        assert dialog._result.text == expected
        assert dialog.status_label.GetLabel() == i18n.text("edit.status_custom_args")

        # Control chars disable insert
        dialog.custom_args.ChangeValue("bad\n/exit")
        dialog._refresh()
        assert not dialog.insert.IsEnabled()
        assert not dialog.copy_button.IsEnabled()

        # Reset clears custom_args and returns insert to disabled
        dialog._reset()
        assert dialog.custom_args.GetValue() == ""
        assert not dialog.insert.IsEnabled()
        assert not dialog.copy_button.IsEnabled()
        assert dialog.draft.IsEnabled()
    finally:
        dialog.Destroy()
        frame.Close()
        wx_session.Yield()
