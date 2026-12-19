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
    path = root / "packs" / product / release / "manifest.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
