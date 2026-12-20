"""Index command-shaped headings from locally verified ICEM reference pages."""

import argparse
import hashlib
import html
import json
import re
from pathlib import Path

from ansys_journal_studio.core.commands.icem_inventory import REFERENCE_PAGES, inventory_paths

HEADING = re.compile(
    r'<p[^>]*>\s*<span class="bold"><strong>(ic_[A-Za-z0-9_]+)</strong></span>(.*?)</p>', re.S
)
ARGUMENT = re.compile(r'<span class="italic"><em>([A-Za-z_][A-Za-z0-9_]*)</em></span>(?:\s*\[([^\]]*)\])?')


def reference_forms(text):
    """Keep marked argument names and bracket defaults, preserving unresolved syntax."""
    forms = {}
    for heading in HEADING.finditer(text):
        name, tail = heading.groups()
        fields = []
        opaque = False
        for match in ARGUMENT.finditer(tail):
            argument, default = match.groups()
            if argument == "args":
                opaque = True
                continue
            field = {"name": argument}
            if default is not None:
                field["default_text"] = html.unescape(default)
            fields.append(field)
        opaque = opaque or bool(ARGUMENT.sub("", tail).strip())
        form = {"fields": fields, "unparsed": opaque}
        if form not in forms.setdefault(name, []):
            forms[name].append(form)
    return forms


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pages-dir", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    pages = []
    for page in REFERENCE_PAGES:
        raw = (args.pages_dir / page).read_bytes()
        html = raw.decode("utf-8")
        forms = reference_forms(html)
        pages.append({"page": page, "sha256": hashlib.sha256(raw).hexdigest(),
                      "names": sorted(forms), "forms": dict(sorted(forms.items()))})
    convention = (args.pages_dir / "ipguide_convention.html").read_bytes()
    index = {"schema_version": 1, "release": "25.2", "pages": pages,
             "convention_sha256": hashlib.sha256(convention).hexdigest()}
    inventory_paths(index)
    args.out.write_text(json.dumps(index, indent=2) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
