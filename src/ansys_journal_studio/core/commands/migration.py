"""Lossless migration of the shipped version-one browser registry."""

from copy import deepcopy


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
