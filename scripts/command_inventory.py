"""Measure shipped command coverage without treating unknown data as verified."""

from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path


def summarize(registry: dict, core_catalogs: dict[str, dict]) -> dict:
    commands = registry["commands"]
    ids = Counter(row["command_id"] for row in commands)
    paths = Counter(
        (row.get("product_id"), row.get("version_id"), row.get("mode_scope"),
         row.get("language"), row.get("command_path"))
        for row in commands
    )
    dimensions = ("product_id", "version_id", "mode_scope", "language", "category",
                  "verification_status", "headless_compatibility")
    return {
        "records": len(commands),
        "unique_ids": len(ids),
        "duplicate_ids": sorted(key for key, count in ids.items() if count > 1),
        "unique_scoped_paths": len(paths),
        "duplicate_scoped_paths": sum(count - 1 for count in paths.values()),
        "dimensions": {
            key: dict(sorted(Counter(str(row.get(key) or "unknown") for row in commands).items()))
            for key in dimensions
        },
        "with_parameters": sum(bool(row.get("parameters")) for row in commands),
        "without_parameters": sum(not row.get("parameters") for row in commands),
        "with_source_url": sum(bool(row.get("source_url")) for row in commands),
        "trailing_slash": sum(str(row.get("command_path", "")).endswith("/") for row in commands),
        "core_comparison": {
            name: compare_core(
                [row for row in commands if row.get("product_id") == product], catalog
            )
            for name, (product, catalog) in sorted(core_catalogs.items())
        },
        "official_inventory_reconciliation": "NOT_RUN",
    }


def compare_core(commands: list[dict], catalog: dict) -> dict:
    # Catalog paths are compared literally. This does not establish release parity.
    core_paths = set(catalog.get("commands", {}))
    registry_paths = {row.get("command_path") for row in commands}
    return {
        "core_paths": len(core_paths),
        "literal_overlap": len(core_paths & registry_paths),
        "core_only": sorted(core_paths - registry_paths),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    package = args.root / "src/ansys_journal_studio"
    registry = json.loads((package / "data/command_registry.json").read_text(encoding="utf-8"))
    core = package / "core/ansys_lint/data"
    catalogs = {
        name: (product, json.loads((core / name).read_text(encoding="utf-8")))
        for name, product in (("fluent_tui.json", "fluent"),
                              ("mapdl_commands.json", "mechanical-apdl"))
    }
    print(json.dumps(summarize(registry, catalogs), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
