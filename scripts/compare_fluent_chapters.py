"""Compare local TUI paths with selected official Fluent chapter headings."""

import argparse
import json
from pathlib import Path

from ansys_journal_studio.core.commands.packs import load_pack

if __package__:
    from .verify_fluent_headings import CHAPTERS, FILE_CHAPTERS, SOLVE_CHAPTERS, fetch_chapters
else:
    from verify_fluent_headings import CHAPTERS, FILE_CHAPTERS, SOLVE_CHAPTERS, fetch_chapters


def compare_chapters(chapters: dict, local_paths: set[str]) -> dict:
    local = {path.lstrip("/") for path in local_paths}
    entries = {}
    all_labels = set()
    for name, chapter in sorted(chapters.items()):
        labels = set(chapter["headings"])
        all_labels.update(labels)
        entries[name] = {
            "url": chapter["url"], "sha256": chapter["sha256"],
            "heading_count": len(labels), "local_path_matches": len(labels & local),
            "missing_count": len(labels - local), "missing": sorted(labels - local),
        }
    return {
        "schema_version": 1, "release": "25.2",
        "scope": "Parsed headings with descriptions in selected chapters",
        "limitations": "Path matches do not establish mode, signature, or full TUI coverage.",
        "unique_chapter_labels": len(all_labels),
        "unique_local_matches": len(all_labels & local),
        "unique_missing_count": len(all_labels - local), "chapters": entries,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--include-solve", action="store_true")
    args = parser.parse_args()
    sources = {**{f"{mode}-mesh": url for mode, url in CHAPTERS.items()},
               **{f"{mode}-file": url for mode, url in FILE_CHAPTERS.items()}}
    if args.include_solve:
        sources.update({f"{mode}-solve": url for mode, url in SOLVE_CHAPTERS.items()})
    chapters = fetch_chapters(sources)
    paths = {row["command_path"] for row in load_pack("fluent", "25.2")["commands"]}
    result = compare_chapters(chapters, paths)
    args.out.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
