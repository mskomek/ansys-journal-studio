"""Load checksum-pinned command packs from the installed package."""

import hashlib
import json
from pathlib import Path

from .migration import migrate_mapdl_catalog, migrate_registry
from .mapdl_dictionary import add_dictionary_names
from .mapdl_notation import add_mapdl_notation
from .icem_inventory import add_icem_inventory
from .reviewed import apply_reviewed
from .validation import validate_registry
from .workflows import project_workflows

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
    if "dictionary_source" in manifest:
        if manifest["format"] != "mapdl-core-v1":
            raise ValueError("dictionary index requires a MAPDL pack")
        dictionary_raw = _inside(data_root, manifest["dictionary_source"]).read_bytes()
        if hashlib.sha256(dictionary_raw).hexdigest() != manifest["dictionary_sha256"]:
            raise ValueError("dictionary checksum mismatch")
        dictionary = json.loads(dictionary_raw)
        registry = add_dictionary_names(registry, dictionary)
    if "inventory_source" in manifest:
        if (product, release, manifest["format"]) != ("icem", "25.2", "registry-v2"):
            raise ValueError("unsupported command inventory")
        inventory_raw = _inside(data_root, manifest["inventory_source"]).read_bytes()
        if hashlib.sha256(inventory_raw).hexdigest() != manifest.get("inventory_sha256"):
            raise ValueError("inventory checksum mismatch")
        registry = add_icem_inventory(registry, json.loads(inventory_raw))
    if "reviewed_source" in manifest:
        review_path = _inside(data_root, manifest["reviewed_source"])
        review_raw = review_path.read_bytes()
        if hashlib.sha256(review_raw).hexdigest() != manifest.get("reviewed_sha256"):
            raise ValueError("reviewed overlay checksum mismatch")
        registry = apply_reviewed(registry, json.loads(review_raw))
    if "notation_source" in manifest:
        if ((product, release, manifest["format"]) != ("mechanical-apdl", "25.2", "mapdl-core-v1")
                or "dictionary_source" not in manifest):
            raise ValueError("unsupported notation inventory")
        notation_raw = _inside(data_root, manifest["notation_source"]).read_bytes()
        if hashlib.sha256(notation_raw).hexdigest() != manifest.get("notation_sha256"):
            raise ValueError("notation checksum mismatch")
        registry = add_mapdl_notation(registry, json.loads(notation_raw), dictionary)
    errors = validate_registry(registry)
    if errors:
        raise ValueError("invalid command pack: " + "; ".join(errors[:5]))
    if any(row["product_id"] != product or row["version_id"] != release
           for row in registry["commands"]):
        raise ValueError("pack contains records outside its scope")
    workflows = registry.get("workflow_packs", [])
    if not isinstance(workflows, list):
        raise ValueError("workflow_packs must be a list")
    if any(not isinstance(flow, dict) or flow.get("product_id") != product
           or flow.get("version_id") != release for flow in workflows):
        raise ValueError("workflow outside pack scope")
    project_workflows(registry["commands"], workflows)
    return registry


def load_catalog(data_root: Path = DATA_ROOT) -> tuple[list[dict], list[dict]]:
    """Load commands and their validated workflow definitions together."""
    commands, workflows = [], []
    for product, release in available_packs(data_root):
        registry = load_pack(product, release, data_root)
        commands.extend(registry["commands"])
        workflows.extend(registry.get("workflow_packs", []))
    project_workflows(commands, workflows)
    return commands, workflows
