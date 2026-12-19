from scripts.compare_fluent_inventories import compare


def test_path_comparison_preserves_menu_slashes(tmp_path):
    first, second = tmp_path / "a", tmp_path / "b"
    first.write_text("a/\na/\nb\n", encoding="utf-8")
    second.write_text("/a/\nc\n", encoding="utf-8")
    result = compare([("1", first), ("2", second)])
    assert result["1"]["duplicates"] == 1
    assert result["2"]["added"] == result["2"]["removed"] == result["2"]["retained"] == 1
