import importlib.util
import sys
from pathlib import Path

import pytest

from ansys_journal_studio.plugin_export import export_payload


def test_exported_host_panel_lints_local_file(wx_session, tmp_path):
    wx = pytest.importorskip("wx")
    payload = export_payload(tmp_path / "payload")
    entry = payload / "engine/ansys_lint/__init__.py"
    name = "_test_studio_host_panel"
    spec = importlib.util.spec_from_file_location(name, entry,
                                                   submodule_search_locations=[str(entry.parent)])
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    parent = wx.Frame(None)
    try:
        spec.loader.exec_module(module)
        fixture = Path(__file__).parent / "fixtures/ansys/fluent_missing_version.jou"
        panel = module.create_plugin()["page_factory"](parent, [str(fixture)])
        button = next(child for child in panel.GetChildren()
                      if isinstance(child, wx.Button) and child.GetLabel() == "Lint selected files")
        event = wx.CommandEvent(wx.EVT_BUTTON.typeId, button.GetId())
        button.GetEventHandler().ProcessEvent(event)
        output = next(child for child in panel.GetChildren() if isinstance(child, wx.TextCtrl))
        assert "FLUENT_VERSION_MISSING" in output.GetValue()
    finally:
        parent.Destroy()
        wx_session.Yield()
        for key in tuple(sys.modules):
            if key == name or key.startswith(name + "."):
                sys.modules.pop(key, None)
