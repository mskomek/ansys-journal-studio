import json
from pathlib import Path

EVIDENCE = (
    Path(__file__).resolve().parents[1]
    / "reports/command-builder/W12/official-source-diff.json"
)
RELEASES = {"24.2", "25.1", "25.2", "26.1"}
PRODUCTS = {"AEDT", "AQWA", "Ansys Motion", "System Coupling"}


def _load_evidence():
    return json.loads(EVIDENCE.read_text(encoding="utf-8"))


def test_w12_product_release_rows_have_direct_versioned_sources():
    evidence = _load_evidence()
    rows = evidence["version_matrix"]
    assert len(rows) == 16
    assert {row["product"] for row in rows} == PRODUCTS
    assert {row["ansys_release"] for row in rows} == RELEASES
    for product in PRODUCTS:
        product_rows = [row for row in rows if row["product"] == product]
        assert len(product_rows) == 4
        for row in product_rows:
            assert row["status"] == "PASS"
            assert row["sources"]
            assert all(
                source["direct_check"]["http_status"] == 200
                and source["direct_check"]["body_sha256"]
                for source in row["sources"]
            )


def test_w12_pyanSys_mappings_keep_package_and_desktop_versions_distinct():
    evidence = _load_evidence()
    api = {row["product_or_surface"]: row for row in evidence["official_api_versions"]}
    pyaedt = api["AEDT / PyAEDT"]
    assert pyaedt["package_version"] == "1.12.0"
    assert "2024 R2 and 2025 R1" in pyaedt["directly_supported_mapping"]
    assert "PyEDB gRPC" in pyaedt["directly_verified_delta"]
    pysc = api["System Coupling / PySystemCoupling"]
    assert pysc["package_version"] == "0.13.1"
    assert "2023 R1 and later" in pysc["directly_supported_mapping"]
    assert "launch(version='252')" in pysc["directly_supported_mapping"]
    assert api["AQWA API package"]["status"] == "NOT_CONFIRMED_IN_SEARCHED_SOURCES"
    assert api["Ansys Motion API package"]["status"] == "NOT_CONFIRMED_IN_SEARCHED_SOURCES"


def test_w12_blocks_challenge_pages_and_limits_unverified_migration_deltas():
    evidence = _load_evidence()
    checks = evidence["direct_http_checks"]
    assert any(row["access_class"] == "BLOCKED_CHALLENGE" for row in checks)
    assert any(row["http_status"] == 308 for row in checks)
    assert any(row["http_status"] == 404 for row in checks)
    sc = next(
        row
        for row in evidence["source_backed_release_differences"]
        if row["comparison"] == "System Coupling 25.1 migration guide"
    )
    assert "no 25.1-to-25.2 field-type delta is asserted" in sc["scope"]
