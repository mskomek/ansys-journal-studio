"""Index command-shaped headings from locally verified ICEM reference pages."""

import argparse
import hashlib
import json
import re
from pathlib import Path

from ansys_journal_studio.core.commands.icem_inventory import REFERENCE_PAGES, inventory_paths


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pages-dir", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    pages = []
    for page in REFERENCE_PAGES:
        raw = (args.pages_dir / page).read_bytes()
        html = raw.decode("utf-8")
        names = re.findall(r'<p[^>]*>\s*<span class="bold"><strong>(ic_[A-Za-z0-9_]+)</strong></span>', html)
        pages.append({"page": page, "sha256": hashlib.sha256(raw).hexdigest(), "names": sorted(set(names))})
    index = {"schema_version": 1, "release": "25.2", "pages": pages}
    inventory_paths(index)
    args.out.write_text(json.dumps(index, indent=2) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
