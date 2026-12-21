import json
from pathlib import Path

EVIDENCE = (
    Path(__file__).resolve().parents[1]
    / "reports/command-builder/W09/official-source-diff.json"
)


def _load_evidence():
    return json.loads(EVIDENCE.read_text(encoding="utf-8"))


def test_mapdl_release_toc_membership_and_deltas_are_reproducible():
    evidence = _load_evidence()
    releases = evidence["dictionary"]["releases"]
    assert [row["ansys_release"] for row in releases] == ["24.2", "25.1", "25.2", "26.1"]
    assert [row["dictionary_label_count"] for row in releases] == [1366, 1368, 1370, 1371]
    assert all(row["http_status"] == 200 for row in releases)
    assert all(len(row["dictionary_labels"]) == row["dictionary_label_count"] for row in releases)

    expected = [(3, 1, 3), (3, 1, 0), (3, 2, 2)]
    differences = evidence["dictionary"]["adjacent_release_differences"]
    assert len(differences) == len(expected)
    for row, (added_count, removed_count, description_count) in zip(differences, expected):
        before = next(item for item in releases if item["ansys_release"] == row["from_release"])
        after = next(item for item in releases if item["ansys_release"] == row["to_release"])
        before_labels = set(before["dictionary_labels"])
        after_labels = set(after["dictionary_labels"])
        assert row["added_labels"] == sorted(after_labels - before_labels)
        assert row["removed_labels"] == sorted(before_labels - after_labels)
        assert len(row["added_labels"]) == added_count
        assert len(row["removed_labels"]) == removed_count
        assert len(row["description_changes"]) == description_count
        assert row["signature_or_default_changes"].startswith("not asserted")


def test_pymapdl_package_version_is_not_a_mapdl_release_mapping():
    evidence = _load_evidence()
    api = evidence["pymapdl_api"]
    assert api["docs_stable_version"] == "0.74"
    assert api["current_pypi_version"] == "0.74.1"
    assert api["documented_versions"][:5] == ["dev", "0.74", "0.73", "0.72", "0.71"]
    assert api["mapdl_release_to_pymapdl_package_mapping"].startswith("UNKNOWN")
    statuses = {
        row["requested_url"]: row["chain"][-1]["status"]
        for row in api["source_checks"]
    }
    assert statuses["https://mapdl.docs.pyansys.com/versions.json"] == 200
    assert statuses["https://pypi.org/pypi/ansys-mapdl-core/json"] == 200
    assert statuses["https://mapdl.docs.pyansys.com/version/stable/getting_started/compatibility.html"] == 404
    assert len(evidence["release_notes"]["candidate_urls_checked"]) == 24
    assert all(row["chain"][-1]["status"] == 404 for row in evidence["release_notes"]["candidate_urls_checked"])
