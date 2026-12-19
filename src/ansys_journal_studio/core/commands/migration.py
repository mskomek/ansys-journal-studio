"""Lossless migration of the shipped version-one browser registry."""

from copy import deepcopy
from hashlib import sha256


def migrate_registry(registry: dict) -> dict:
    if registry.get("schema_version") != 1:
        raise ValueError("Expected a version-one registry")
    result = []
    for row in registry["commands"]:
        command = {
            key: deepcopy(row[key])
            for key in ("command_id", "product_id", "version_id", "mode_scope", "language",
                        "command_path", "dependencies", "preconditions", "headless_compatibility")
            if key in row
        }
        # A v1 parameter label cannot establish type, order or a default.
        command.update(kind="unknown", parameter_status="unknown", parameters=[], prompts=[],
                       workflows=[], sources=[], field_evidence=[], verification_status="unknown",
                       legacy=deepcopy(row))
        result.append(command)
    return {"schema_version": 2, "commands": result}


def migrate_mapdl_catalog(catalog: dict) -> dict:
    if catalog.get("schema_version") != 1 or catalog.get(
        "source_id"
    ) != "ansys-mapdl-command-reference-25r2":
        raise ValueError("unsupported MAPDL catalog")
    commands = []
    for path, original in sorted(catalog["commands"].items()):
        ident = sha256(path.upper().encode("utf-8")).hexdigest()[:16]
        commands.append({
            "command_id": f"mapdl.{ident}", "product_id": "mechanical-apdl",
            "version_id": "25.2", "mode_scope": "unknown", "language": "apdl",
            "command_path": path, "kind": "unknown", "parameter_status": "unknown",
            "parameters": [], "prompts": [], "workflows": [], "sources": [],
            "field_evidence": [], "verification_status": "unknown",
            "headless_compatibility": "unknown", "legacy": deepcopy(original),
        })
    return {"schema_version": 2, "commands": commands}
