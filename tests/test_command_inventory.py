from scripts.command_inventory import compare_core, summarize


def test_inventory_preserves_unknown_and_scoped_counts():
    row = {"command_id": "a", "product_id": "fluent", "version_id": "25.2",
           "command_path": "/file/", "parameters": []}
    report = summarize({"commands": [row, {**row, "command_id": "b", "version_id": "26.1"}]}, {})
    assert report["records"] == report["unique_scoped_paths"] == 2
    assert report["dimensions"]["mode_scope"] == {"unknown": 2}
    assert report["without_parameters"] == report["trailing_slash"] == 2
    assert report["official_inventory_reconciliation"] == "NOT_RUN"


def test_inventory_detects_duplicates_and_literal_core_gaps():
    row = {"command_id": "a", "command_path": "/file"}
    report = summarize({"commands": [row, row]}, {})
    assert report["duplicate_ids"] == ["a"]
    assert report["duplicate_scoped_paths"] == 1
    assert compare_core([row], {"commands": {"/file": {}, "/other": {}}}) == {
        "core_paths": 2, "literal_overlap": 1, "core_only": ["/other"]
    }
