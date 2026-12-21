import json
from pathlib import Path

EVIDENCE = (
    Path(__file__).resolve().parents[1]
    / "reports/command-builder/W10/official-source-diff.json"
)
RELEASES = ["24.2", "25.1", "25.2", "26.1"]
PRODUCTS = {"Mechanical", "Workbench", "SpaceClaim/Discovery", "DesignModeler"}


def _load_evidence():
    return json.loads(EVIDENCE.read_text(encoding="utf-8"))


def test_w10_product_release_matrix_preserves_auth_blocks():
    evidence = _load_evidence()
    rows = evidence["version_matrix"]
    assert len(rows) == 16
    assert {row["product"] for row in rows} == PRODUCTS
    assert {row["ansys_release"] for row in rows} == set(RELEASES)
    for product in PRODUCTS:
        product_rows = [row for row in rows if row["product"] == product]
        assert len(product_rows) == 4
        assert all(row["status"] == "BLOCKED" for row in product_rows)
        assert all(row["direct_checks"] for row in product_rows)
        assert all(
            "Candidate product guide paths were not established as canonical"
            in row["scope_limit"]
            for row in product_rows
        )
    assert any(
        check["http_status"] == 401
        and check["access_class"] == "BLOCKED_AUTH"
        for check in evidence["direct_http_checks"]
    )


def test_w10_api_package_versions_are_separate_from_desktop_versions():
    api = _load_evidence()["official_api_versions"]
    by_product = {row["product_or_surface"]: row for row in api}
    assert by_product["Mechanical / PyMechanical"]["package_version"] == "0.13.5"
    assert by_product["Mechanical / PyMechanical"]["stable_docs_version"] == "0.13"
    assert "2024 R2 and later" in by_product["Mechanical / PyMechanical"][
        "directly_supported_mapping"
    ]
    assert by_product["SpaceClaim / Discovery / PyAnsys Geometry"][
        "package_version"
    ] == "0.18.5"
    assert "cells are blank" in by_product[
        "SpaceClaim / Discovery / PyAnsys Geometry"
    ]["directly_supported_mapping"]
    assert by_product["Workbench / PyWorkbench"]["package_version"] == "0.15.0"
    designmodeler = by_product["DesignModeler"]
    assert designmodeler["status"] == "NOT_CONFIRMED_IN_SEARCHED_SOURCES"
    assert any(
        check["http_status"] == 404
        and "ansys-designmodeler-core" in check["requested_url"]
        for check in _load_evidence()["direct_http_checks"]
    )
