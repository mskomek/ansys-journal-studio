"""Compare catalog paths with installed Fluent GUI help IDs as research leads."""

import argparse
import hashlib
import json
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from pathlib import Path

from ansys_journal_studio.core.commands.packs import load_pack


def compare_help(source: Path, commands: list[dict], release: str) -> dict:
    checksum = hashlib.sha256()
    with source.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            checksum.update(block)
    sections = Counter()
    root = None
    for event, element in ET.iterparse(source, events=("start", "end")):
        if root is None and event == "start":
            root = element.attrib.copy()
            if element.tag != "book" or root.get("id") != "flu_help":
                raise ValueError("expected Fluent GUI help XML")
        if event == "end" and element.tag == "sect2":
            sections[element.get("id", "")] += 1
            element.clear()
    paths = defaultdict(list)
    for row in commands:
        path = row["command_path"]
        if path.startswith("/"):
            paths[path.strip("/").replace("/", "_")].append(row["command_id"])
    matches = []
    ambiguous = []
    for ident, commands_for_id in sorted(paths.items()):
        if not sections[ident]:
            continue
        if sections[ident] != 1 or len(commands_for_id) != 1:
            ambiguous.append({"help_id": ident, "command_ids": sorted(commands_for_id)})
        else:
            matches.append({"command_id": commands_for_id[0], "help_id": ident})
    return {
        "schema_version": 1,
        "source": {"type": "installed_fluent_gui_help", "release": release,
                   "release_basis": "operator supplied installation version",
                   "sha256": checksum.hexdigest(), "bytes": source.stat().st_size},
        "scope": "GUI help section IDs only; derived ID matches are research leads",
        "match_rule": "strip outer slash and replace path separators with underscores",
        "catalog_count": len(commands), "help_sections": sum(sections.values()),
        "matched_count": len(matches), "ambiguous_count": len(ambiguous),
        "unmatched_count": len(commands) - len(matches) - sum(
            len(item["command_ids"]) for item in ambiguous
        ),
        "matches": matches, "ambiguous": ambiguous,
        "tui_signature_verification": "NOT_PERFORMED",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--release", required=True, choices=("25.2",))
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    commands = load_pack("fluent", args.release)["commands"]
    report = compare_help(args.source, commands, args.release)
    args.out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
