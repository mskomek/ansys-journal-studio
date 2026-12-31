"""Verify narrow source-backed overlays never enable command rendering."""

from copy import deepcopy

import pytest

from ansys_journal_studio.core.commands.packs import load_pack
from ansys_journal_studio.core.commands.render import render_command
from ansys_journal_studio.core.commands.reviewed import apply_reviewed


def test_reviewed_fluent_paths_keep_unknown_signatures():
    rows = load_pack("fluent", "25.2")["commands"]
    reviewed = [row for row in rows if row["verification_status"] == "documented"]
    assert len(reviewed) == 4788
    assert sum(row["mode_scope"] == "meshing" for row in reviewed) == 1034
    assert sum(row["mode_scope"] == "solution" for row in reviewed) == 3412
    assert sum(row["mode_scope"] == "all" for row in reviewed) == 338
    assert sum(row["mode_scope"] == "unknown" for row in reviewed) == 4
    assert sum(row["kind"] == "menu" for row in reviewed) == 647
    mesh_check = next(row for row in reviewed if row["command_path"] == "/mesh/check")
    assert mesh_check["mode_scope"] == "solution"
    assert mesh_check["parameter_status"] == "unknown"
    geometry = next(row for row in reviewed if row["command_path"] == "/mesh/adapt/geometry/manage/add")
    assert geometry["extensions"]["documented_parameter_defaults"] == {"exponent": 0}
    complete = [row for row in reviewed if row["parameter_status"] == "complete"]
    assert {row["command_path"] for row in complete} == {
        "/solve/initialize/initialize-flow", "switch-to-solution-mode", "cd", "!cd", "?",
        "ti-menu-load-string",
        "/file/start-transcript", "/file/confirm-overwrite?", "/file/write-case",
        "/file/write-case-data", "/file/write-mesh", "/define/models/energy",
        "/define/models/viscous/kw-sst?", "/define/boundary-conditions/zone-type",
        "/solve/monitors/residual/print?", "/solve/monitors/residual/plot?",
        "/mesh/auto-mesh", "/exit",
    }
    assert render_command(next(row for row in complete
                               if row["command_path"] == "/solve/initialize/initialize-flow")).text == (
        "/solve/initialize/initialize-flow\n"
    )
    standalone = {row["command_path"]: row for row in complete}
    assert render_command(standalone["switch-to-solution-mode"]).text == "switch-to-solution-mode\n"
    assert render_command(standalone["cd"]).text == "cd\n"
    assert render_command(standalone["!cd"]).text == "!cd\n"
    assert render_command(standalone["?"]).text == "?\n"
    assert render_command(standalone["ti-menu-load-string"], {
        "command_string": "display open-window 2 mesh"
    }).text == '(ti-menu-load-string "display open-window 2 mesh")\n'
    assert not render_command(standalone["ti-menu-load-string"]).ready
    inline = [row for row in reviewed if row.get("extensions", {}).get("tui_inline_form") == "example"]
    assert {row["command_path"] for row in inline} == {
        "/file/read-case", "/file/set-tui-version", "/solve/iterate", "/solve/initialize/hyb-initialization",
    }
    assert all(not render_command(row).ready for row in reviewed if row not in complete + inline)
    compression = next(row for row in reviewed if row["command_path"].endswith("/compression-level"))
    assert compression["parameter_status"] == "partial"
    assert compression["parameters"][0]["default"] == {"kind": "literal", "value": 1}
    assert compression["parameters"][0]["constraints"] == {"min": 0, "max": 9}
    assert "parameters.compression-level.default" in {e["field"] for e in compression["field_evidence"]}
    boundary = next(row for row in reviewed if row["command_path"].endswith("/smooth-boundary"))
    assert boundary["extensions"]["documented_default_token"] == "no"
    assert {e["field"] for e in boundary["field_evidence"]} >= {
        "command_path", "kind", "mode_scope", "extensions.documented_default_token"
    }
    method = next(row for row in reviewed if row["command_path"].endswith("/remove-slivers/method"))
    assert method["extensions"]["documented_default_token"] == "fast"
    shared = next(row for row in rows if row["command_path"] == "/file/read-case")
    assert shared["mode_scope"] == "all"
    assert {source["mode_scope"] for source in shared["sources"] if source.get("mode_scope")} == {
        "meshing", "solution",
    }


def test_overlay_rejects_wrong_path_and_preserves_input():
    registry = {"schema_version": 2, "commands": [{
        "command_id": "a", "command_path": "/a", "mode_scope": "unknown",
        "verification_status": "unknown", "version_id": "1",
    }]}
    review = {"schema_version": 1, "sources": [{"source_id": "s", "release": "1"}],
              "records": [{"command_id": "a", "command_path": "/wrong", "kind": "menu",
                           "mode_scope": "meshing", "source_id": "s", "locator": "test"}]}
    before = deepcopy(registry)
    with pytest.raises(ValueError, match="does not match"):
        apply_reviewed(registry, review)
    assert registry == before
    review["records"][0]["command_path"] = "/a"
    result = apply_reviewed(registry, review)
    assert result["commands"][0]["kind"] == "menu"
    assert registry == before


def test_shared_mode_requires_and_keeps_both_source_records():
    registry = {"schema_version": 2, "commands": [{
        "command_id": "shared", "command_path": "/shared/run", "mode_scope": "unknown",
        "version_id": "25.2", "parameter_status": "unknown", "verification_status": "unknown",
    }]}
    review = {
        "schema_version": 1,
        "sources": [
            {"source_id": "mesh", "release": "25.2", "mode_scope": "meshing"},
            {"source_id": "solution", "release": "25.2", "mode_scope": "solution"},
        ],
        "records": [{
            "command_id": "shared", "command_path": "/shared/run", "kind": "executable",
            "mode_scope": "all", "source_id": "mesh", "locator": "Meshing path",
            "mode_scope_evidence": [
                {"source_id": "mesh", "locator": "Meshing path"},
                {"source_id": "solution", "locator": "Solution path"},
            ],
        }],
    }
    row = apply_reviewed(registry, review)["commands"][0]
    assert row["mode_scope"] == "all" and row["parameter_status"] == "unknown"
    assert {source["mode_scope"] for source in row["sources"]} == {"meshing", "solution"}
    assert {item["source_id"] for item in row["field_evidence"]
            if item["field"] == "mode_scope"} == {"mesh", "solution"}
    review["records"][0]["mode_scope_evidence"] = review["records"][0]["mode_scope_evidence"][:1]
    with pytest.raises(ValueError, match="both modes"):
        apply_reviewed(registry, review)
