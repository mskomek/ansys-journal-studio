"""Attach read-only syntax names from the versioned MAPDL command reference."""

import re
from hashlib import sha256

BASE = "https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/ans_cmd/"
PAGE = re.compile(r"Hlp_C_[A-Za-z0-9_-]+\.html")
FIELD = re.compile(r"(?:[A-Za-z][A-Za-z0-9_]*|--)")
HASH = re.compile(r"[0-9a-f]{64}")


def notation_entries(index, dictionary):
    if (index.get("schema_version") != 1 or index.get("release") != "25.2"
            or index.get("source_url") != BASE + "Hlp_C_CmdTOC.html"
            or not HASH.fullmatch(str(index.get("source_sha256", "")))):
        raise ValueError("invalid MAPDL notation index")
    entries = index.get("entries")
    if not isinstance(entries, list) or len(entries) != len(dictionary["labels"]):
        raise ValueError("MAPDL notation scope differs from dictionary")
    labels = set(dictionary["labels"])
    result = {}
    for entry in entries:
        if not isinstance(entry, dict):
            raise ValueError("invalid MAPDL notation entry")
        name, status = entry.get("name"), entry.get("status")
        if name in result or name not in labels:
            raise ValueError("duplicate or unknown MAPDL notation name")
        if status == "ambiguous_link":
            pages = entry.get("pages")
            if not isinstance(pages, list) or len(pages) < 2 or any(
                not PAGE.fullmatch(str(page)) for page in pages
            ):
                raise ValueError("invalid ambiguous MAPDL link")
        elif status in ("parsed", "missing_syntax", "name_mismatch", "unsupported_fields"):
            if not PAGE.fullmatch(str(entry.get("page", ""))) or not HASH.fullmatch(
                str(entry.get("sha256", ""))
            ):
                raise ValueError("invalid MAPDL notation source")
        else:
            raise ValueError("MAPDL notation has an unverified fetch")
        fields = entry.get("fields")
        if status == "parsed":
            if not isinstance(fields, list) or any(not FIELD.fullmatch(str(f)) for f in fields):
                raise ValueError("invalid MAPDL notation fields")
        elif fields is not None:
            raise ValueError("unparsed MAPDL notation cannot carry fields")
        result[name] = entry
    return result


def add_mapdl_notation(registry, index, dictionary):
    entries = notation_entries(index, dictionary)
    commands = []
    for original in registry["commands"]:
        entry = entries.get(original["command_path"])
        if not entry or entry["status"] != "parsed" or original["parameter_status"] == "complete":
            commands.append(original)
            continue
        row = {**original, "extensions": dict(original.get("extensions", {}))}
        ident = sha256(entry["name"].encode("utf-8")).hexdigest()[:16]
        source_id = "mapdl-25r2-notation-" + ident
        source = {"source_id": source_id, "release": "25.2", "url": BASE + entry["page"],
                  "source_sha256": entry["sha256"], "rights_status": "unverified"}
        row["sources"] = [*original["sources"], source]
        row["extensions"]["documented_fields"] = [{"name": f} for f in entry["fields"]]
        row["field_evidence"] = [
            *original["field_evidence"],
            {"field": "extensions.documented_fields", "source_id": source_id,
             "level": "documented", "locator": "Command syntax line"},
        ]
        commands.append(row)
    return {**registry, "commands": commands}
