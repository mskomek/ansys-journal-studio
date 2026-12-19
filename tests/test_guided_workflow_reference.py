import pytest

from ansys_journal_studio.core.commands.packs import load_pack
from ansys_journal_studio.core.commands.workflows import ordered_stages
from ansys_journal_studio.gui.browser_views import reference_workflows


def test_watertight_reference_has_scoped_sources_and_partial_order():
    pack = load_pack("fluent", "25.2")
    flows = reference_workflows(pack["workflow_packs"], "fluent", "25.2", "meshing")
    assert len(flows) == 1
    flow = flows[0]
    stages = ordered_stages(flow)
    ids = [stage["id"] for stage in stages]
    assert ids.index("import") < ids.index("surface")
    assert ids.index("local_sizing") < ids.index("surface")
    assert ids.index("regions") < ids.index("volume")
    assert ids.index("layers") < ids.index("volume")
    assert all(not stage["commands"] for stage in stages)
    assert reference_workflows([flow], "fluent", "25.2", "solution") == []
    assert reference_workflows([flow], "mechanical-apdl") == []
    flow["stages"][0]["commands"] = ["unverified"]
    with pytest.raises(ValueError, match="no command mappings"):
        ordered_stages(flow)


def test_native_guide_reference_is_read_only(wx_session):
    pytest.importorskip("wx")
    from ansys_journal_studio.gui.frame import AnsysFrame

    pack = load_pack("fluent", "25.2")
    frame = AnsysFrame()
    try:
        pane = frame.command_pane
        pane.set_view("workflow")
        pane.set_context("fluent", "25.2")
        pane.set_commands(pack["commands"], pack["workflow_packs"])
        key = ("group", "reference", "fluent-25r2-watertight-guide", "local_sizing")
        assert key in pane._nodes
        pane.tree.SelectItem(pane._nodes[key])
        wx_session.Yield()
        assert "ansyshelp.ansys.com" in pane.help.GetValue()
        assert not pane.insert_button.IsEnabled()
        assert not pane.edit_button.IsEnabled()
    finally:
        frame.Close()
        wx_session.Yield()
