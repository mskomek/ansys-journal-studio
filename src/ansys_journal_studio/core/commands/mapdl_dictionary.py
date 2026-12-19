"""Add source-indexed MAPDL names without inferring signatures or command kinds."""

import re
from hashlib import sha256


def add_dictionary_names(registry: dict, index: dict) -> dict:
    if index.get("schema_version") != 1 or index.get("release") != "25.2":
        raise ValueError("unsupported MAPDL dictionary index")
    labels = index.get("labels")
    if (not isinstance(labels, list) or not labels
            or any(not isinstance(label, str) or not re.fullmatch(r"[*/~]?[A-Z][A-Z0-9_]*", label)
                   for label in labels) or len(labels) != len(set(labels))):
        raise ValueError("invalid MAPDL dictionary labels")
    if index.get("source_url") != (
        "https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/"
        "ans_cmd/Hlp_C_CmdTOC.html"
    ):
        raise ValueError("unexpected MAPDL dictionary source")
    if not isinstance(index.get("source_sha256"), str) or not re.fullmatch(
        r"[0-9a-f]{64}", index["source_sha256"]
    ):
        raise ValueError("invalid MAPDL dictionary source digest")
    commands = list(registry["commands"])
    existing = {row["command_path"].upper() for row in commands}
    source = {
        "source_id": "mapdl-25r2-command-dictionary", "release": "25.2",
        "url": index["source_url"], "title": "Mechanical APDL Command Dictionary",
        "source_sha256": index["source_sha256"], "rights_status": "unverified",
    }
    for path in sorted(set(labels) - existing):
        ident = sha256(path.encode("utf-8")).hexdigest()[:16]
        commands.append({
            "command_id": f"mapdl.{ident}", "product_id": "mechanical-apdl",
            "version_id": "25.2", "mode_scope": "unknown", "language": "apdl",
            "command_path": path, "kind": "unknown", "parameter_status": "unknown",
            "parameters": [], "prompts": [], "workflows": [], "sources": [source.copy()],
            "field_evidence": [{"field": "command_path", "source_id": source["source_id"],
                                "level": "documented", "locator": f"Command Dictionary: {path}"}],
            "verification_status": "unknown", "headless_compatibility": "unknown",
        })
    return {**registry, "commands": commands}
