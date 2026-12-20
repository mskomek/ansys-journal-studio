"""Verify alternative MAPDL area construction paths retain source-backed order."""

from ansys_journal_studio.core.commands.packs import load_pack
from ansys_journal_studio.core.commands.workflows import project_workflows
from ansys_journal_studio.gui.i18n import catalog


def test_geometry_workflow_alternatives():
    pack = load_pack("mechanical-apdl", "25.2")
    flows, _ = project_workflows(pack["commands"], pack["workflow_packs"])
    by_id = {flow["id"]: flow for flow in flows}
    expected = {"keypoints": ["/PREP7", "K", "A"], "lines": ["/PREP7", "K", "L", "AL"]}
    for variant, paths in expected.items():
        flow = by_id[f"mapdl-25r2-geometry-{variant}"]
        assert [row["command_path"] for stage in flow["stages"] for row in stage["commands"]] == paths
        sources = {source["source_id"] for source in flow["sources"]}
        assert all(edge["source_id"] in sources for edge in flow["edges"])
        for language in ("en", "tr"):
            assert flow["label_key"] in catalog(language)
            assert all(stage["label_key"] in catalog(language) for stage in flow["stages"])
