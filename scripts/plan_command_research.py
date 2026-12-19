"""Plan reproducible public command research packets without invoking a model."""

import argparse
import hashlib
import json
from collections import defaultdict
from pathlib import Path

from ansys_journal_studio.core.commands.packs import load_catalog

SCOPE = ("product_id", "version_id", "mode_scope", "language")


def encode(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
            + "\n").encode("utf-8")


def research_packets(commands, size=32):
    if not 15 <= size <= 40:
        raise ValueError("packet size must be between 15 and 40")
    groups = defaultdict(list)
    seen = set()
    for row in commands:
        ident = row["command_id"]
        if ident in seen:
            raise ValueError("duplicate command ID")
        seen.add(ident)
        if row.get("kind") == "menu" and row["verification_status"] in ("documented", "runtime"):
            continue
        if row["parameter_status"] == "complete" and row["verification_status"] in (
            "documented", "runtime"
        ):
            continue
        scope = tuple(row[key] for key in SCOPE)
        groups[scope].append({"command_id": ident, "command_path": row["command_path"]})
    packets = {}
    for scope, rows in sorted(groups.items()):
        def priority(row):
            path = row["command_path"]
            # Start with file and mesh paths as research leads, without assigning modes.
            rank = 0 if path.startswith("/file/") else 1 if path.startswith("/mesh/") else 2
            return rank, path, row["command_id"]

        rows.sort(key=priority)
        scope_data = dict(zip(SCOPE, scope, strict=True))
        scope_hash = hashlib.sha256(encode(scope_data)).hexdigest()[:12]
        for offset in range(0, len(rows), size):
            ident = f"research-{scope_hash}-{offset // size + 1:04d}"
            packets[ident] = {"packet_id": ident, "scope": scope_data,
                              "commands": rows[offset:offset + size]}
    return packets


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--packet", help="Write this packet instead of the index")
    args = parser.parse_args()
    commands, _ = load_catalog()
    packets = research_packets(commands)
    if args.packet:
        if args.packet not in packets:
            parser.error("unknown packet ID")
        result = packets[args.packet]
    else:
        result = {"schema_version": 1, "packets": [
            {"packet_id": ident, "scope": packet["scope"],
             "count": len(packet["commands"]), "sha256": hashlib.sha256(encode(packet)).hexdigest()}
            for ident, packet in packets.items()
        ]}
    args.out.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n",
                        encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
