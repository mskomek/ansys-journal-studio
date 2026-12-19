"""Load checksum-pinned command packs from the installed package."""

import hashlib
import json
from pathlib import Path

from .migration import migrate_mapdl_catalog, migrate_registry
from .validation import validate_registry

DATA_ROOT = Path(__file__).resolve().parents[2] / "data"


def available_packs(data_root: Path = DATA_ROOT) -> list[tuple[str, str]]:
    return sorted((path.parent.parent.name, path.parent.name)
                  for path in (data_root / "packs").glob("*/*/manifest.json"))


def _inside(root: Path, relative: str) -> Path:
    path = (root / relative).resolve()
    if not path.is_relative_to(root.resolve()):
        raise ValueError("pack path escapes data directory")
    return path


def load_pack(product: str, release: str, data_root: Path = DATA_ROOT) -> dict:
    if any(not value or "/" in value or "\\" in value or value in {".", ".."}
           for value in (product, release)):
        raise ValueError("invalid pack identifier")
    manifest_path = _inside(data_root, f"packs/{product}/{release}/manifest.json")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if (manifest.get("schema_version"), manifest.get("product_id"), manifest.get("version_id")) != (
        1, product, release
    ):
        raise ValueError("pack manifest identity mismatch")
    source_root = data_root.parent if manifest.get("source_scope") == "package" else data_root
    source = _inside(source_root, manifest["source"])
    raw = source.read_bytes()
    if hashlib.sha256(raw).hexdigest() != manifest["sha256"]:
        raise ValueError("pack checksum mismatch")
    registry = json.loads(raw)
    if manifest["format"] == "legacy-v1":
        registry = migrate_registry(registry)
    elif manifest["format"] == "mapdl-core-v1":
        registry = migrate_mapdl_catalog(registry)
    elif manifest["format"] != "registry-v2":
        raise ValueError("unsupported pack format")
    errors = validate_registry(registry)
    if errors:
        raise ValueError("invalid command pack: " + "; ".join(errors[:5]))
    if any(row["product_id"] != product or row["version_id"] != release
           for row in registry["commands"]):
        raise ValueError("pack contains records outside its scope")
    return registry
