"""Check packet paths against explicitly selected official Fluent 25.2 chapters."""

import argparse
import hashlib
import json
import re
import urllib.request
from collections import defaultdict
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path

CHAPTERS = {
    "meshing": (
        "https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/flu_tcl/"
        "tgd_tcl_tui_mesh.html"
    ),
    "solution": (
        "https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/flu_tcl/x1-60006.html"
    ),
}
FILE_CHAPTERS = {
    "meshing": (
        "https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/flu_tcl/"
        "tgd_tcl_tui_file.html"
    ),
    "solution": (
        "https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/flu_tcl/x1-50005.html"
    ),
}
SOLVE_CHAPTERS = {
    "solution": (
        "https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/flu_tcl/x1-1000010.html"
    ),
}


class HeadingParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.headings = defaultdict(list)
        self._in_heading = False
        self._in_description = False
        self._parts = []
        self._heading = None

    def handle_starttag(self, tag, attrs):
        if tag == "dt":
            self._in_heading = True
            self._parts = []
        elif tag == "p" and self._heading and not self._in_heading:
            self._in_description = True
            self._parts = []

    def handle_data(self, data):
        if self._in_heading or self._in_description:
            self._parts.append(data)

    def handle_endtag(self, tag):
        if tag == "dt" and self._in_heading:
            self._heading = re.sub(r"\s+", " ", "".join(self._parts)).strip()
            self._in_heading = False
            self._parts = []
        elif tag == "p" and self._in_description:
            value = re.sub(r"\s+", " ", "".join(self._parts)).strip()
            self.headings[self._heading].append(value)
            self._in_description = False
            self._heading = None
            self._parts = []


class ChapterRedirectGuard(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if newurl not in {*CHAPTERS.values(), *FILE_CHAPTERS.values(), *SOLVE_CHAPTERS.values()}:
            raise ValueError("unexpected source redirect")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def fetch_chapters(selected=CHAPTERS):
    opener = urllib.request.build_opener(ChapterRedirectGuard())
    chapters = {}
    for mode, url in selected.items():
        with opener.open(url, timeout=40) as response:
            raw = response.read()
        parser = HeadingParser()
        parser.feed(raw.decode("utf-8"))
        normalized = json.dumps(dict(parser.headings), sort_keys=True,
                                ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        chapters[mode] = {"url": url, "sha256": hashlib.sha256(raw).hexdigest(),
                          "headings_sha256": hashlib.sha256(normalized).hexdigest(),
                          "headings": parser.headings}
    return chapters


def compare_paths(commands, chapters):
    results = []
    for row in commands:
        path = row["command_path"]
        heading = path.lstrip("/")
        matches = []
        for mode, chapter in chapters.items():
            for description in chapter["headings"].get(heading, []):
                matches.append({"mode_scope": mode,
                                "description_starts_with_enters": description.startswith("Enters ")})
        results.append({"command_id": row["command_id"], "command_path": path, "matches": matches})
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--packet", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--chapter", choices=("mesh", "file"), default="mesh")
    args = parser.parse_args()
    packet = json.loads(args.packet.read_text(encoding="utf-8"))
    scope = packet["scope"]
    if scope["product_id"] != "fluent" or scope["version_id"] != "25.2" or scope["language"] != "tui":
        parser.error("only Fluent 25.2 TUI packets are supported")
    chapters = fetch_chapters(FILE_CHAPTERS if args.chapter == "file" else CHAPTERS)
    report = {"packet_id": packet["packet_id"], "release": "25.2",
              "accessed_utc": datetime.now(timezone.utc).isoformat(),
              "sources": {mode: {k: v for k, v in chapter.items() if k != "headings"}
                          for mode, chapter in chapters.items()},
              "results": compare_paths(packet["commands"], chapters),
              "signature_verification": "NOT_PERFORMED"}
    args.out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
