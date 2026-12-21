from ansys_journal_studio.gui.browser_views import browser_entries, mode_matches, search_text


def test_views_preserve_ids_and_sort():
    rows = [
        {"command_id": "b", "product_id": "fluent", "version_id": "25.2",
         "mode_scope": "unknown", "command_path": "/mesh/b"},
        {"command_id": "a", "product_id": "fluent", "version_id": "25.2",
         "mode_scope": "unknown", "command_path": "/mesh/a",
         "legacy": {"category": "Mesh", "summary": "Example"}},
    ]
    for view in ("workflow", "tree", "az"):
        entries = browser_entries(rows, view)
        assert {row["command_id"] for _, row in entries} == {"a", "b"}
    assert browser_entries(rows, "az")[0][1]["command_id"] == "a"
    assert "example" in search_text(rows[1])


def test_shared_scope_matches_each_fluent_mode_filter():
    assert mode_matches("all", "meshing")
    assert mode_matches("all", "solution")
    assert not mode_matches("all", "unknown")
    assert mode_matches("unknown", "unknown")
