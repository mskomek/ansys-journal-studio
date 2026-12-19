"""Report the installed offline packs and their unresolved command IDs."""

import argparse
import json
from pathlib import Path

from ansys_journal_studio.core.commands.coverage import coverage_report
from ansys_journal_studio.core.commands.packs import DATA_ROOT, available_packs, load_pack


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--unresolved", type=Path, required=True)
    args = parser.parse_args()
    packs = available_packs()
    rows = [row for product, release in packs
            for row in load_pack(product, release)["commands"]]
    report = coverage_report(rows)
    unresolved = report.pop("unresolved")
    report["unresolved_count"] = len(unresolved)
    report["packs"] = []
    for product, release in packs:
        manifest = json.loads((DATA_ROOT / "packs" / product / release / "manifest.json")
                              .read_text(encoding="utf-8"))
        entry = {"product": product, "release": release,
                 "source_sha256": manifest["sha256"], "source_license_review": "unverified"}
        if "reviewed_sha256" in manifest:
            entry["reviewed_sha256"] = manifest["reviewed_sha256"]
        report["packs"].append(entry)
    args.out.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n",
                        encoding="utf-8", newline="\n")
    args.unresolved.write_text(
        "".join(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n" for row in unresolved),
        encoding="utf-8", newline="\n",
    )


if __name__ == "__main__":
    main()
