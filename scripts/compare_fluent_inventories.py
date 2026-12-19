"""Compare archived path lists without assigning command modes or signatures."""

import argparse
import hashlib
import json
from pathlib import Path


def inspect(path):
    raw = path.read_bytes()
    lines = [line.strip() for line in raw.decode("utf-8-sig").splitlines() if line.strip()]
    paths = {"/" + line.lstrip("/") for line in lines}
    return paths, {"sha256": hashlib.sha256(raw).hexdigest(), "lines": len(lines),
                   "unique_paths": len(paths), "duplicates": len(lines) - len(paths)}


def compare(files):
    result, previous = {}, None
    for release, path in files:
        paths, summary = inspect(path)
        if previous is not None:
            summary.update(added=len(paths - previous), removed=len(previous - paths),
                           retained=len(paths & previous))
        result[release] = summary
        previous = paths
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inventory", nargs="+", help="ordered release=path pairs")
    args = parser.parse_args()
    files = []
    for item in args.inventory:
        release, separator, path = item.partition("=")
        if not separator or not release or any(release == name for name, _ in files):
            parser.error("expected unique release=path pairs")
        files.append((release, Path(path)))
    print(json.dumps(compare(files), indent=2))


if __name__ == "__main__":
    main()
