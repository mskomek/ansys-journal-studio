import hashlib
import json
from copy import deepcopy

import pytest

from ansys_journal_studio.core.commands import load_pack, migrate_registry, validate_registry
from ansys_journal_studio.core.commands.validation import validate_command


def command():
    return {
        "command_id": "test", "product_id": "fixture", "version_id": "1",
        "mode_scope": "test", "language": "test", "command_path": "/example",
        "kind": "executable", "parameter_status": "complete", "verification_status": "unknown",
        "parameters": [
            {"name": "count", "type": "integer", "required": True,
             "default": {"kind": "literal", "value": 0}},
            {"name": "flag", "type": "boolean", "required": False,
             "default": {"kind": "literal", "value": False}},
        ],
        "prompts": [{"id": "a", "parameter": "count", "next": "b"},
                    {"id": "b", "parameter": "flag"}],
        "prompt_start": "a",
    }


def test_defaults_and_graph_validation():
    row = command()
    assert not validate_command(row)
    row["prompts"][1]["next"] = "a"
    assert "cyclic prompt graph" in validate_command(row)
    row = command()
    row["parameters"][0]["default"]["value"] = False
    assert any("invalid default value" in error for error in validate_command(row))
    row["parameters"][0]["default"] = {"kind": "unknown", "value": 0}
    assert any("cannot carry a value" in error for error in validate_command(row))
    row = command()
    row["parameters"][0]["constraints"] = {"integer_ranges": [[4, 2]]}
    assert any("invalid integer ranges" in error for error in validate_command(row))
    assert any("duplicate command ID" in error for error in validate_registry(
        {"schema_version": 2, "commands": [command(), command()]}))


def test_migration_preserves_rows_and_does_not_infer_defaults():
    legacy = {"schema_version": 1, "commands": [
        {"command_id": "x", "product_id": "fluent", "version_id": "25.2",
         "mode_scope": "unknown", "language": "tui", "command_path": "/file/",
         "parameters": ["untyped"], "extra": {"flag": False}}
    ]}
    original = deepcopy(legacy)
    migrated = migrate_registry(legacy)
    assert not validate_registry(migrated)
    assert migrated["commands"][0]["legacy"] == legacy["commands"][0]
    assert migrated["commands"][0]["parameter_status"] == "unknown"
    assert migrated["commands"][0]["parameters"] == []
    assert legacy == original


def test_source_evidence_is_required_for_verified_claims():
    row = command()
    row["verification_status"] = "documented"
    assert validate_command(row)
    row["sources"] = [{"source_id": "s", "url": "https://example.org/doc", "release": "1"}]
    row["field_evidence"] = [{"source_id": "s", "field": "command_path",
                              "level": "documented", "locator": "section 1"}]
    assert not validate_command(row)
    row["field_evidence"][0]["source_id"] = "missing"
    assert validate_command(row)


def test_pack_rejects_corruption_and_escape(tmp_path):
    folder = tmp_path / "packs/fixture/1"
    folder.mkdir(parents=True)
    raw = json.dumps({"schema_version": 2, "commands": [command()]}).encode()
    (tmp_path / "records.json").write_bytes(raw)
    manifest = {"schema_version": 1, "product_id": "fixture", "version_id": "1",
                "format": "registry-v2", "source": "records.json",
                "sha256": hashlib.sha256(raw).hexdigest()}
    path = folder / "manifest.json"
    path.write_text(json.dumps(manifest))
    assert len(load_pack("fixture", "1", tmp_path)["commands"]) == 1
    (tmp_path / "records.json").write_bytes(b"corrupt")
    with pytest.raises(ValueError, match="checksum"):
        load_pack("fixture", "1", tmp_path)
    manifest["source"] = "../outside.json"
    path.write_text(json.dumps(manifest))
    with pytest.raises(ValueError, match="escapes"):
        load_pack("fixture", "1", tmp_path)


def test_shipped_pack_migrates_offline():
    pack = load_pack("fluent", "25.2")
    assert len(pack["commands"]) == 4953
    assert all(row["parameter_status"] in ("unknown", "partial", "complete") for row in pack["commands"])
    assert set(row["command_path"] for row in pack["commands"] if row["parameter_status"] == "complete") == {
        "/define/boundary-conditions/zone-type",
        "/define/models/energy",
        "/define/models/viscous/kw-sst?",
        "/exit",
        "/file/confirm-overwrite?",
        "/file/start-transcript",
        "/file/write-case",
        "/file/write-case-data",
        "/file/write-mesh",
        "/mesh/auto-mesh",
        "/solve/initialize/initialize-flow",
        "/solve/monitors/residual/plot?",
        "/solve/monitors/residual/print?",
        "switch-to-solution-mode",
        "cd",
        "!cd",
        "?",
        "ti-menu-load-string",
    }
    assert sum(row["parameter_status"] == "partial" for row in pack["commands"]) == 8


def test_mapdl_pack_preserves_curated_entries():
    pack = load_pack("mechanical-apdl", "25.2")
    assert len(pack["commands"]) == 1375
    assert len({row["command_id"] for row in pack["commands"]}) == 1375
    documented = {row["command_path"] for row in pack["commands"]
                  if row["parameter_status"] == "complete"}
    assert documented == {"/PREP7", "FINISH", "/POST1", "SOLVE", "ALLSEL", "/CLEAR",
                          "/SOLU", "/POST26", "/TITLE", "/UNITS", "MAT", "TYPE", "REAL",
                          "CSYS", "MSHKEY", "NLGEOM", "AUTOTS", "KBC", "TIME", "DELTIM",
                          "NSUBST", "EPLOT", "NPLOT", "SAVE", "RESUME", "AMESH", "VMESH",
                          "LMESH", "NUMCMP", "N", "K", "L", "E", "A", "MP", "D", "F",
                          "ET", "CMSEL", "PSTRES", "ERESX", "TREF", "MSHAPE", "ANTYPE",
                          "OUTRES", "NSEL", "ESEL", "KSEL", "LSEL", "ASEL", "VSEL", "MODOPT",
                          "MXPAND", "SET", "PLNSOL", "PRNSOL", "PLESOL", "CNVTOL", "NROPT",
                          "LNSRCH", "PRED", "TIMINT", "TRNOPT", "HROPT", "HARFRQ", "ACEL",
                          "OMEGA", "SF", "SFA", "SFE", "DK", "DL", "DA", "FK", "LSCLEAR",
                          "LSWRITE", "LSSOLVE", "WPCSYS"}
    partial = {row["command_path"] for row in pack["commands"]
               if row["parameter_status"] == "partial"}
    assert partial == {"LSTR", "BLC4", "VEXT", "CM", "CP", "CE", "DDELE", "FDELE", "LUMPM",
                       "TUNIF", "RSYS", "EQSLV", "BF", "BFE", "ESIZE", "LESIZE"}
    assert all(row["parameter_status"] == "unknown" for row in pack["commands"]
               if row["command_path"] not in documented | partial)
