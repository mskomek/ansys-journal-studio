"""Compare curated MAPDL paths with command labels linked by the 25.2 dictionary."""

import argparse
import hashlib
import json
import re
from datetime import UTC, datetime
from html.parser import HTMLParser
from pathlib import Path
from urllib.request import urlopen

from ansys_journal_studio.core.commands.packs import load_pack

SOURCE = ("https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/"
          "ans_cmd/Hlp_C_CmdTOC.html")
REVIEWED_SHA256 = "837787e9a0b95612fd8aba84e33d9dc6c200488d973dd2e1d5d861ed1899f8ff"
COMMAND_LINK = re.compile(r"Hlp_C_[A-Za-z0-9_-]+\.html")
COMMAND_LABEL = re.compile(r"[*/~]?[A-Z][A-Z0-9_]*")


class DictionaryLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.active = None
        self.links = []

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self.active = [dict(attrs).get("href", ""), ""]

    def handle_data(self, data):
        if self.active is not None:
            self.active[1] += data

    def handle_endtag(self, tag):
        if tag == "a" and self.active is not None:
            self.links.append(self.active)
            self.active = None


def dictionary_labels(raw: bytes) -> set[str]:
    parser = DictionaryLinks()
    parser.feed(raw.decode("utf-8"))
    start = next((i for i, (href, label) in enumerate(parser.links)
                  if href == "Hlp_C_CH3.html" and "Dictionary" in label), None)
    if start is None:
        raise ValueError("command dictionary section not found")
    end = next((i for i, (href, _) in enumerate(parser.links[start + 1:], start + 1)
                if href == "Hlp_C_CH1.html"), None)
    if end is None:
        raise ValueError("command dictionary section boundary not found")
    return {label.strip() for href, label in parser.links[start + 1:end]
            if COMMAND_LINK.fullmatch(href) and COMMAND_LABEL.fullmatch(label.strip())}


def compare(raw: bytes, local: set[str]) -> dict:
    official = dictionary_labels(raw)
    if not official:
        raise ValueError("empty command dictionary")
    local = {path.upper() for path in local}
    return {
        "schema_version": 1, "release": "25.2", "source_url": SOURCE,
        "source_sha256": hashlib.sha256(raw).hexdigest(),
        "scope": "Unique uppercase command-shaped labels linked to command pages in the dictionary",
        "limitations": "Excludes external links and nonmatching labels; aliases are not resolved.",
        "dictionary_labels": len(official), "local_paths": len(local),
        "matched": len(official & local), "missing_count": len(official - local),
        "local_only_count": len(local - official),
        "missing": sorted(official - local), "local_only": sorted(local - official),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--html", type=Path)
    source.add_argument("--fetch", action="store_true")
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--index-out", type=Path, help="Write the reviewed command-label index")
    args = parser.parse_args()
    if args.fetch:
        with urlopen(SOURCE, timeout=60) as response:
            raw = response.read()
    else:
        raw = args.html.read_bytes()
    local = {row["command_path"] for row in load_pack("mechanical-apdl", "25.2")["commands"]}
    result = compare(raw, local)
    result["checked_utc"] = datetime.now(UTC).date().isoformat()
    args.out.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8", newline="\n")
    if args.index_out:
        if hashlib.sha256(raw).hexdigest() != REVIEWED_SHA256:
            parser.error("dictionary differs from the reviewed source")
        index = {"schema_version": 1, "release": "25.2", "source_url": SOURCE,
                 "source_sha256": REVIEWED_SHA256, "labels": sorted(dictionary_labels(raw))}
        args.index_out.write_text(json.dumps(index, indent=2) + "\n",
                                  encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
