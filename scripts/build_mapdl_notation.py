"""Collect source-linked MAPDL syntax field names from the versioned dictionary."""

import argparse
import hashlib
import json
import re
import sys
import threading
import time
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from pathlib import Path
from urllib.request import Request, urlopen

BASE = "https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/ans_cmd/"
INDEX = BASE + "Hlp_C_CmdTOC.html"
LINK = re.compile(r"Hlp_C_[A-Za-z0-9_-]+\.html")
NAME = re.compile(r"[*/~]?[A-Z][A-Z0-9_]*")
FIELD = re.compile(r"(?:[A-Za-z][A-Za-z0-9_]*|--)")
_lock = threading.Lock()
_next_request = 0.0


class Links(HTMLParser):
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


class Syntax(HTMLParser):
    def __init__(self):
        super().__init__()
        self.active = False
        self.done = False
        self.parts = []

    def handle_starttag(self, tag, attrs):
        if self.done:
            return
        if tag == "div" and "refnamediv" in dict(attrs).get("class", "").split():
            self.active = True
        if self.active and tag == "br":
            self.done = True
            self.active = False

    def handle_data(self, data):
        if self.active:
            self.parts.append(data)


def dictionary_links(raw):
    parser = Links()
    parser.feed(raw.decode("utf-8"))
    start = next(i for i, (href, label) in enumerate(parser.links)
                 if href == "Hlp_C_CH3.html" and "Dictionary" in label)
    end = next(i for i, (href, _) in enumerate(parser.links)
               if i > start and href == "Hlp_C_CH1.html")
    result = defaultdict(set)
    for href, label in parser.links[start + 1:end]:
        label = label.strip()
        if LINK.fullmatch(href) and NAME.fullmatch(label):
            result[label].add(href)
    return dict(result)


def syntax_fields(raw, name):
    parser = Syntax()
    parser.feed(raw.decode("utf-8"))
    if not parser.done:
        return None, "missing_syntax"
    parts = [" ".join(part.split()) for part in "".join(parser.parts).split(",")]
    if not parts or parts[0] != name:
        return None, "name_mismatch"
    if any(not FIELD.fullmatch(part) for part in parts[1:]):
        return None, "unsupported_fields"
    return parts[1:], "parsed"


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def fetch(url):
    global _next_request
    for attempt in range(3):
        with _lock:
            delay = _next_request - time.monotonic()
            if delay > 0:
                time.sleep(delay)
            _next_request = time.monotonic() + 0.4
        try:
            request = Request(url, headers={"User-Agent": "MAPDL-notation-verifier/1.0"})
            with urlopen(request, timeout=30) as response:
                if response.url != url:
                    raise ValueError("unexpected redirect")
                return response.read()
        except (OSError, ValueError):
            if attempt == 2:
                raise
            time.sleep(2 ** attempt)


def inspect_page(item):
    name, href = item
    entry = {"name": name, "page": href}
    try:
        raw = fetch(BASE + href)
        fields, status = syntax_fields(raw, name)
        entry.update(sha256=digest(raw), status=status, fields=fields)
    except (OSError, ValueError, UnicodeError):
        entry.update(status="fetch_error", fields=None)
    return entry


def build(dictionary, previous=None):
    raw = fetch(INDEX)
    links = dictionary_links(raw)
    if set(links) != set(dictionary["labels"]):
        raise ValueError("live dictionary labels differ from the pinned scope")
    cached = {}
    if previous:
        if previous.get("release") != "25.2":
            raise ValueError("invalid resume release")
        cached = {e["name"]: e for e in previous["entries"]}
    entries, pending = [], []
    for name, pages in sorted(links.items()):
        if len(pages) != 1:
            entries.append({"name": name, "pages": sorted(pages), "status": "ambiguous_link",
                            "fields": None})
            continue
        page = next(iter(pages))
        prior = cached.get(name, {})
        if prior.get("page") == page and prior.get("sha256") and prior.get("status") != "fetch_error":
            entries.append(prior)
        else:
            pending.append((name, page))
    with ThreadPoolExecutor(max_workers=3) as executor:
        for index, entry in enumerate(executor.map(inspect_page, pending), 1):
            entries.append(entry)
            if index % 100 == 0:
                print(f"Verified {index}/{len(pending)} pages", file=sys.stderr, flush=True)
    return {"schema_version": 1, "release": "25.2", "source_url": INDEX,
            "source_sha256": digest(raw), "entries": sorted(entries, key=lambda e: e["name"])}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dictionary", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--resume", type=Path)
    args = parser.parse_args()
    dictionary = json.loads(args.dictionary.read_text(encoding="utf-8"))
    previous = json.loads(args.resume.read_text(encoding="utf-8")) if args.resume else None
    result = build(dictionary, previous)
    args.out.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8", newline="\n")
    if any(entry["status"] == "fetch_error" for entry in result["entries"]):
        raise SystemExit("Some pages were unavailable; inspect output and resume.")


if __name__ == "__main__":
    main()
