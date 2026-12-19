from scripts.compare_fluent_chapters import compare_chapters


def test_chapter_comparison_does_not_count_shared_paths_twice():
    chapters = {
        "meshing": {"url": "https://example.org/m", "sha256": "a",
                    "headings": {"mesh/a": ["x"], "mesh/shared": ["x"]}},
        "solution": {"url": "https://example.org/s", "sha256": "b",
                     "headings": {"mesh/shared": ["x"], "mesh/b": ["x"]}},
    }
    report = compare_chapters(chapters, {"/mesh/shared"})
    assert report["unique_chapter_labels"] == 3
    assert report["unique_local_matches"] == 1
    assert report["unique_missing_count"] == 2
