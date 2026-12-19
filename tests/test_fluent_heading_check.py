from scripts.verify_fluent_headings import HeadingParser, compare_paths


def test_nested_menu_headings_and_actions_are_kept():
    parser = HeadingParser()
    parser.feed(
        '<dl><dt><code>mesh/</code>menu/</dt><dd><p>Enters a menu.</p>'
        '<dl><dt><code>mesh/menu/</code>set</dt><dd><p>Sets a value.</p></dd></dl>'
        '</dd></dl>'
    )
    assert "mesh/menu/" in parser.headings
    assert "mesh/menu/set" in parser.headings
    results = compare_paths(
        [{"command_id": "a", "command_path": "/mesh/menu/"},
         {"command_id": "b", "command_path": "/mesh/missing"}],
        {"meshing": {"headings": parser.headings}},
    )
    assert results[0]["matches"][0]["description_starts_with_enters"]
    assert results[1]["matches"] == []
