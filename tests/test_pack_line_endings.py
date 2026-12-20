"""Keep checksum-pinned resources identical on Windows and in Git checkouts."""

import json

from ansys_journal_studio.core.commands.packs import DATA_ROOT


def test_pack_resources_use_canonical_lf():
    for manifest_path in (DATA_ROOT / "packs").glob("*/*/manifest.json"):
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        source_root = DATA_ROOT.parent if manifest.get("source_scope") == "package" else DATA_ROOT
        paths = [source_root / manifest["source"]]
        paths.extend(DATA_ROOT / manifest[key] for key in ("reviewed_source", "dictionary_source")
                     if key in manifest)
        for path in paths:
            assert b"\r\n" not in path.read_bytes(), str(path)
