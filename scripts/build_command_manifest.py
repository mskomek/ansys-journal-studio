"""Regenerate the manifest for the shipped legacy Fluent registry."""

import hashlib
import json
from pathlib import Path


def main():
    root = Path(__file__).resolve().parents[1] / "src/ansys_journal_studio/data"
    source = "command_registry.json"
    registry = json.loads((root / source).read_text(encoding="utf-8"))
    product, release = registry["product_id"], registry["version_id"]
    manifest = {
        "schema_version": 1,
        "product_id": product,
        "version_id": release,
        "format": "legacy-v1",
        "source": source,
        "sha256": hashlib.sha256((root / source).read_bytes()).hexdigest(),
    }
    reviewed = f"packs/{product}/{release}/reviewed.json"
    if (root / reviewed).exists():
        manifest["reviewed_source"] = reviewed
        manifest["reviewed_sha256"] = hashlib.sha256((root / reviewed).read_bytes()).hexdigest()
    path = root / "packs" / product / release / "manifest.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8", newline="\n")
    for registry_path in (root / "packs").glob("*/*/registry.json"):
        product, release = registry_path.parent.parent.name, registry_path.parent.name
        manifest = {
            "schema_version": 1, "product_id": product, "version_id": release,
            "format": "registry-v2",
            "source": registry_path.relative_to(root).as_posix(),
            "sha256": hashlib.sha256(registry_path.read_bytes()).hexdigest(),
        }
        inventory = registry_path.parent / "inventory.json"
        if inventory.exists():
            manifest["inventory_source"] = inventory.relative_to(root).as_posix()
            manifest["inventory_sha256"] = hashlib.sha256(inventory.read_bytes()).hexdigest()
        (registry_path.parent / "manifest.json").write_text(
            json.dumps(manifest, indent=2) + "\n", encoding="utf-8", newline="\n"
        )
    package = root.parent
    source = "core/ansys_lint/data/mapdl_commands.json"
    manifest = {
        "schema_version": 1, "product_id": "mechanical-apdl", "version_id": "25.2",
        "format": "mapdl-core-v1", "source_scope": "package", "source": source,
        "sha256": hashlib.sha256((package / source).read_bytes()).hexdigest(),
    }
    dictionary = "packs/mechanical-apdl/25.2/dictionary.json"
    if (root / dictionary).exists():
        manifest["dictionary_source"] = dictionary
        manifest["dictionary_sha256"] = hashlib.sha256((root / dictionary).read_bytes()).hexdigest()
    notation = "packs/mechanical-apdl/25.2/notation.json"
    if (root / notation).exists():
        manifest["notation_source"] = notation
        manifest["notation_sha256"] = hashlib.sha256((root / notation).read_bytes()).hexdigest()
    reviewed = "packs/mechanical-apdl/25.2/reviewed.json"
    if (root / reviewed).exists():
        manifest["reviewed_source"] = reviewed
        manifest["reviewed_sha256"] = hashlib.sha256((root / reviewed).read_bytes()).hexdigest()
    path = root / "packs/mechanical-apdl/25.2/manifest.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
