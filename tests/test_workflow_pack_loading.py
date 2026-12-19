"""Check the pack-to-browser workflow contract with synthetic metadata."""

import hashlib
import json

import pytest

from ansys_journal_studio.core.commands.packs import load_catalog, load_pack
from ansys_journal_studio.gui.browser_views import browser_entries


def write_pack(root, workflow):
    folder = root / "packs/fixture/1"
    folder.mkdir(parents=True)
    command = {
        "command_id": "a", "product_id": "fixture", "version_id": "1",
        "mode_scope": "test", "language": "test", "command_path": "/example",
        "kind": "unknown", "parameter_status": "unknown", "verification_status": "unknown",
        "parameters": [], "prompts": [],
    }
    raw = json.dumps({"schema_version": 2, "commands": [command],
                      "workflow_packs": [workflow]}).encode()
    (root / "records.json").write_bytes(raw)
    (folder / "manifest.json").write_text(json.dumps({
        "schema_version": 1, "product_id": "fixture", "version_id": "1",
        "format": "registry-v2", "source": "records.json",
        "sha256": hashlib.sha256(raw).hexdigest(),
    }))


def workflow():
    return {
        "id": "flow", "product_id": "fixture", "version_id": "1", "mode_scope": "test",
        "sources": [{"source_id": "fixture", "url": "https://example.org", "release": "1",
                     "level": "documented", "locator": "synthetic fixture",
                     "accessed_utc": "2026-12-19"}],
        "stages": [{"id": "setup", "source_id": "fixture", "commands": ["a"]}],
    }


def test_catalog_preserves_workflow_definitions(tmp_path):
    write_pack(tmp_path, workflow())
    commands, flows = load_catalog(tmp_path)
    entries = browser_entries(commands, "workflow", flows)
    assert entries[0][0][0][1] == "flow"
    assert entries[0][1]["command_id"] == "a"


def test_invalid_workflow_rejected_at_load(tmp_path):
    flow = workflow()
    flow["stages"][0]["commands"] = ["missing"]
    write_pack(tmp_path, flow)
    with pytest.raises(ValueError, match="unknown workflow command"):
        load_pack("fixture", "1", tmp_path)


def test_native_browser_receives_workflows(wx_session, tmp_path):
    pytest.importorskip("wx")
    from ansys_journal_studio.gui.frame import AnsysFrame

    write_pack(tmp_path, workflow())
    commands, flows = load_catalog(tmp_path)
    frame = AnsysFrame()
    try:
        frame.command_pane.set_view("workflow")
        frame._commands_loaded(commands, flows)
        assert frame.command_pane._packs == flows
        assert frame.command_pane._entries_cache["workflow"][0][0][0][1] == "flow"
    finally:
        frame.Close()
        wx_session.Yield()
