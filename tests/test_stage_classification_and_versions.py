"""Tests for workflow stage classification, API version fallback, Fluent params, and 720p layout."""

from __future__ import annotations

import pytest

wx = pytest.importorskip("wx")

from ansys_journal_studio.core.commands.packs import load_catalog  # noqa: E402
from ansys_journal_studio.core.commands.render import render_command  # noqa: E402
from ansys_journal_studio.gui.browser_views import browser_entries  # noqa: E402
from ansys_journal_studio.gui.command_edit_dialog import CommandEditDialog  # noqa: E402
from ansys_journal_studio.gui.command_pane import CommandBrowserPane  # noqa: E402
from ansys_journal_studio.gui.frame import AnsysFrame  # noqa: E402


@pytest.fixture(scope="module")
def shipped_catalog():
    return load_catalog()


def test_zero_unclassified_across_full_catalog(shipped_catalog):
    commands, packs = shipped_catalog
    assert len(commands) == 7211
    entries = browser_entries(commands, "workflow", packs)
    assert len(entries) >= len(commands)
    unclassified = [
        row for groups, row in entries
        if any(key == ("group", "workflow", "unknown") or label == "Unclassified"
               for key, label in groups)
    ]
    assert unclassified == []


def test_fluent_meshing_stage_order_is_top_to_bottom(shipped_catalog):
    commands, packs = shipped_catalog
    meshing_rows = [
        row for row in commands
        if row["product_id"] == "fluent" and row["mode_scope"] == "meshing"
    ]
    entries = browser_entries(meshing_rows, "workflow", ())
    stage_order = []
    for groups, _row in entries:
        label = groups[-1][1]
        if label not in stage_order:
            stage_order.append(label)

    expected_order = [
        "1. Session & File I/O",
        "2. Geometry & CAD Import",
        "3. Global & Local Sizing",
        "4. Surface Mesh & Repair",
        "5. Regions, Zones & Boundary Layers",
        "6. Volume Mesh & Quality",
        "7. Display & Switch to Solution",
    ]
    assert stage_order == expected_order
    assert stage_order.index("2. Geometry & CAD Import") < stage_order.index("3. Global & Local Sizing")
    assert stage_order.index("3. Global & Local Sizing") < stage_order.index("4. Surface Mesh & Repair")
    assert stage_order.index("4. Surface Mesh & Repair") < stage_order.index("6. Volume Mesh & Quality")
    assert stage_order[-1] == "7. Display & Switch to Solution"


def test_fluent_solution_stage_order_puts_post_processing_last(shipped_catalog):
    commands, _packs = shipped_catalog
    solution_rows = [
        row for row in commands
        if row["product_id"] == "fluent" and row["mode_scope"] in ("solution", "all", "unknown")
    ]
    entries = browser_entries(solution_rows, "workflow", ())
    stage_order = []
    for groups, _row in entries:
        label = groups[-1][1]
        if label not in stage_order:
            stage_order.append(label)

    assert stage_order == [
        "1. Case, Data & Session",
        "2. Mesh & Domain",
        "3. Models, Materials & Parameters",
        "4. Boundary & Cell Zone Conditions",
        "5. Solver Controls & Monitors",
        "6. Initialize & Solve",
        "7. Post-Processing, Reports & Export",
    ]
    assert stage_order[-1] == "7. Post-Processing, Reports & Export"


@pytest.mark.parametrize("release", ["24.2", "25.1", "25.2", "26.1"])
def test_command_browser_supports_all_api_versions(wx_session, shipped_catalog, release):
    commands, packs = shipped_catalog
    frame = wx.Frame(None)
    pane = CommandBrowserPane(frame, lambda *_args, **_kwargs: None)
    try:
        pane.set_view("workflow")
        pane.set_commands(commands, packs)
        pane.set_context("fluent", release)
        assert pane._total > 0
        assert pane._shown > 0
        assert ("group", "workflow", "unknown") not in pane._nodes
        if release == "25.2":
            assert pane._fallback_release is None
            assert "Baseline catalog" not in pane.count.GetLabel()
        else:
            assert pane._fallback_release == "25.2"
            assert f"Baseline catalog: 25.2 (requested {release})" in pane.count.GetLabel()
    finally:
        frame.Destroy()
        wx_session.Yield()


CORE_FLUENT_EXPECTATIONS = [
    ("/file/start-transcript", {}, '/file/start-transcript "fluent-run.trn"\n'),
    ("/file/confirm-overwrite?", {}, "/file/confirm-overwrite? yes\n"),
    ("/file/write-case", {}, '/file/write-case "case.cas.h5"\n'),
    ("/file/write-case-data", {}, '/file/write-case-data "result.cas.h5"\n'),
    ("/file/write-mesh", {}, '/file/write-mesh "mesh.msh.h5"\n'),
    ("/define/models/energy", {}, "/define/models/energy yes\n"),
    ("/define/models/viscous/kw-sst?", {}, "/define/models/viscous/kw-sst? yes\n"),
    ("/define/boundary-conditions/zone-type", {"ZoneName": "inlet"},
     '/define/boundary-conditions/zone-type "inlet" velocity-inlet\n'),
    ("/solve/monitors/residual/print?", {}, "/solve/monitors/residual/print? yes\n"),
    ("/solve/monitors/residual/plot?", {}, "/solve/monitors/residual/plot? yes\n"),
    ("/mesh/auto-mesh", {}, "/mesh/auto-mesh poly-hexcore\n"),
    ("/exit", {}, "/exit yes\n"),
]


def test_core_fluent_commands_have_typed_params_and_render_in_dialog(wx_session, shipped_catalog):
    commands, _packs = shipped_catalog
    by_path = {row["command_path"]: row for row in commands if row["product_id"] == "fluent"}
    frame = wx.Frame(None)
    try:
        for path, supplied, expected in CORE_FLUENT_EXPECTATIONS:
            row = by_path[path]
            assert row["parameter_status"] == "complete"
            assert row["parameters"]
            result = render_command(row, supplied)
            assert result.ready, f"{path}: {result.errors}"
            assert result.text == expected

            dialog = CommandEditDialog(frame, row)
            try:
                assert dialog.fields
                if not supplied:
                    assert dialog.insert.IsEnabled()
                    assert dialog.preview.GetValue() == expected
                else:
                    for name, value in supplied.items():
                        _param, _panel, use, control, _choices = dialog.fields[name]
                        use.SetValue(True)
                        control.ChangeValue(str(value))
                    dialog._refresh()
                    assert dialog.insert.IsEnabled()
                    assert dialog.preview.GetValue() == expected
            finally:
                dialog.Destroy()
    finally:
        frame.Destroy()
        wx_session.Yield()


def test_opening_command_browser_auto_hides_empty_project_pane_at_720p(wx_session, tmp_path):
    config = wx.FileConfig(
        "Ansys720pTest", "Tests", str(tmp_path / "720p.ini"), "", wx.CONFIG_USE_LOCAL_FILE
    )
    frame = AnsysFrame(config=config)
    try:
        frame.SetSize(wx.Size(1280, 720))
        frame.Show()
        frame.toggle_pane("project", True)
        assert frame._aui.GetPane("project").IsShown()
        assert frame._root is None

        frame.toggle_pane("commands", True)
        frame.Layout()
        wx_session.Yield()
        assert frame._aui.GetPane("commands").IsShown()
        assert not frame._aui.GetPane("project").IsShown()
        # Windows CI virtual displays can clamp 1280px frames to 1024px; verify
        # center keeps comfortable width relative to actual client width.
        min_expected = 500 if frame.GetClientSize().width >= 1200 else 300
        assert frame.center.GetSize().width >= min_expected
    finally:
        frame.Close()
        wx_session.Yield()
