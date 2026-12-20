"""Report the installed offline packs and their unresolved command IDs."""

import argparse
import json
from pathlib import Path

from ansys_journal_studio.core.commands.coverage import coverage_report
from ansys_journal_studio.core.commands.icem_inventory import inventory_paths, REFERENCE_ROOT
from ansys_journal_studio.core.commands.packs import DATA_ROOT, available_packs, load_pack


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--unresolved", type=Path, required=True)
    args = parser.parse_args()
    packs = available_packs()
    loaded = {(product, release): load_pack(product, release) for product, release in packs}
    rows = [row for pack in loaded.values() for row in pack["commands"]]
    dictionary = json.loads((DATA_ROOT / "packs/mechanical-apdl/25.2/dictionary.json")
                            .read_text(encoding="utf-8"))
    scope = ("mechanical-apdl", "25.2", "unknown", "apdl")
    icem_index = json.loads((DATA_ROOT / "packs/icem/25.2/inventory.json").read_text(encoding="utf-8"))
    icem_scope = ("icem", "25.2", "unknown", "icem-tcl")
    report = coverage_report(rows, {scope: dictionary["labels"], icem_scope: inventory_paths(icem_index)})
    for summary in report["scopes"]:
        if tuple(summary["scope"].values()) == scope:
            summary["denominator_basis"] = {
                "scope": "Unique uppercase command-shaped dictionary links",
                "source_url": dictionary["source_url"],
                "source_sha256": dictionary["source_sha256"],
                "limitations": "Excludes external links and nonmatching labels; aliases unresolved.",
            }
        elif tuple(summary["scope"].values()) == icem_scope:
            summary["denominator_basis"] = {
                "scope": "Unique command-shaped headings in seven selected Programmer's Guide pages",
                "source_root": REFERENCE_ROOT,
                "notation_source": REFERENCE_ROOT + "ipguide_convention.html",
                "notation_sha256": icem_index["convention_sha256"],
                "pages": [{"page": page["page"], "sha256": page["sha256"]} for page in icem_index["pages"]],
                "limitations": "Matches formatted paragraph headings only; aliases, obsolete entries and other pages remain unclassified.",
            }
    unresolved = report.pop("unresolved")
    report["unresolved_count"] = len(unresolved)
    report["packs"] = []
    for product, release in packs:
        manifest = json.loads((DATA_ROOT / "packs" / product / release / "manifest.json")
                              .read_text(encoding="utf-8"))
        flows = loaded[product, release].get("workflow_packs", [])
        entry = {"product": product, "release": release,
                 "source_sha256": manifest["sha256"], "source_license_review": "unverified",
                 "record_count": len(loaded[product, release]["commands"]),
                 "inventory_status": loaded[product, release].get("inventory_status", "PARTIAL"),
                 "workflow_count": len(flows),
                 "guide_reference_count": sum(bool(flow.get("reference_only")) for flow in flows)}
        for key in ("reviewed_sha256", "dictionary_sha256", "inventory_sha256", "notation_sha256"):
            if key in manifest:
                entry[key] = manifest[key]
        report["packs"].append(entry)
    args.out.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n",
                        encoding="utf-8", newline="\n")
    args.unresolved.write_text(
        "".join(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n" for row in unresolved),
        encoding="utf-8", newline="\n",
    )


if __name__ == "__main__":
    main()
