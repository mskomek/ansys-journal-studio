"""Project ICEM reference headings without assuming signatures or command kinds."""

import re
from hashlib import sha256

REFERENCE_ROOT = "https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/icm_pguide/"
REFERENCE_PAGES = (
    "ipguide_scripting_commands.html", "ipguide_extcommands_geomfn.html",
    "ipguide_blocking_commands.html", "ipguide_meshdir_meshfn.html",
    "ipguide_meshdir_unstructmedfn.html", "ipguide_meshdir_strmedfn.html",
    "ipguide_meshdir_outputfn.html",
)


def inventory_paths(index):
    """Validate the selected reference scope and return its unique identifiers."""
    if index.get("schema_version") != 1 or index.get("release") != "25.2":
        raise ValueError("unsupported ICEM inventory")
    if not re.fullmatch(r"[0-9a-f]{64}", str(index.get("convention_sha256", ""))):
        raise ValueError("invalid ICEM convention digest")
    pages = index.get("pages", [])
    if (not isinstance(pages, list) or any(not isinstance(page, dict) for page in pages)
            or [page.get("page") for page in pages] != list(REFERENCE_PAGES)):
        raise ValueError("unexpected ICEM reference pages")
    paths = set()
    for page in pages:
        if not re.fullmatch(r"[0-9a-f]{64}", str(page.get("sha256", ""))):
            raise ValueError("invalid ICEM reference digest")
        names = page.get("names")
        if (not isinstance(names, list) or not names
                or any(not isinstance(n, str) or not re.fullmatch(r"ic_[A-Za-z0-9_]+", n) for n in names)
                or len(names) != len(set(names))):
            raise ValueError("invalid ICEM reference names")
        forms = page.get("forms")
        if not isinstance(forms, dict) or set(forms) != set(names):
            raise ValueError("invalid ICEM reference forms")
        for variants in forms.values():
            if not isinstance(variants, list) or not variants:
                raise ValueError("invalid ICEM reference variants")
            for variant in variants:
                fields = variant.get("fields") if isinstance(variant, dict) else None
                if (not isinstance(fields, list) or type(variant.get("unparsed")) is not bool
                        or any(not isinstance(f, dict) or not re.fullmatch(
                            r"[A-Za-z_][A-Za-z0-9_]*", str(f.get("name", ""))
                        ) or ("default_text" in f and not isinstance(f["default_text"], str)) for f in fields)):
                    raise ValueError("invalid ICEM reference fields")
        paths.update(names)
    return paths


def add_icem_inventory(registry, index):
    """Add name-only records, preserving independently reviewed signatures."""
    inventory_paths(index)
    commands = list(registry["commands"])
    existing = {row["command_path"] for row in commands}
    for page in index["pages"]:
        source_id = "icem-25r2-" + page["page"].removesuffix(".html")
        source = {"source_id": source_id, "release": "25.2", "url": REFERENCE_ROOT + page["page"],
                  "source_sha256": page["sha256"], "rights_status": "unverified"}
        for path in page["names"]:
            if path in existing:
                continue
            ident = sha256(path.encode("utf-8")).hexdigest()[:16]
            commands.append({
                "command_id": "icem.ref." + ident, "product_id": "icem", "version_id": "25.2",
                "mode_scope": "unknown", "language": "icem-tcl", "command_path": path,
                "kind": "unknown", "parameter_status": "unknown", "parameters": [], "prompts": [],
                "workflows": [], "sources": [source], "verification_status": "documented",
                "extensions": {"documented_forms": page["forms"][path]},
                "field_evidence": [{"field": "command_path", "source_id": source_id,
                                    "level": "documented", "locator": page["page"]},
                                   {"field": "extensions.documented_forms", "source_id": source_id,
                                    "level": "documented", "locator": page["page"]}],
            })
            existing.add(path)
    return {**registry, "commands": commands}
