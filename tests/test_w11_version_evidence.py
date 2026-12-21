import json
from pathlib import Path

EVIDENCE = (
    Path(__file__).resolve().parents[1]
    / "reports/command-builder/W11/official-source-diff.json"
)
RELEASES = {"24.2", "25.1", "25.2", "26.1"}
PRODUCTS = {"CFX-Pre/CFX", "CFD-Post", "ICEM CFD", "TurboGrid"}


def _load_evidence():
    return json.loads(EVIDENCE.read_text(encoding="utf-8"))


def test_w11_selected_versioned_guides_have_direct_success_checks():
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
    assert evidence["access_summary"]["requested_urls"] == 88
    assert evidence["access_summary"]["http_200"] == 87
    assert evidence["access_summary"]["http_301"] == 1


def test_w11_api_versions_and_release_notes_do_not_claim_ccL_deltas():
    evidence = _load_evidence()
    api = {row["product_or_surface"]: row for row in evidence["official_api_versions"]}
    pycfx = api["CFX, CFX-Pre, Solver, CFD-Post / PyCFX"]
    assert pycfx["package_version"] == "0.6.0"
    assert pycfx["stable_docs_version"] == "0.6.0"
    assert "2025 R2 Service Pack 3 and later" in pycfx[
        "directly_supported_mapping"
    ]
    turbogrid = api["TurboGrid / PyTurboGrid"]
    assert turbogrid["package_version"] == "0.9.7"
    assert turbogrid["stable_docs_version"] == "0.9.4"
    assert api["ICEM CFD Python API"]["status"] == "NOT_CONFIRMED_IN_SEARCHED_SOURCES"
    differences = evidence["source_backed_release_differences"]
    assert len(differences) == 5
    assert all("scope" in row for row in differences)
    assert all(
        row["scope"] != "No CCL grammar change claimed."
        or "No CCL signature change claimed." in row["scope"]
        for row in differences
    )
    assert evidence["access_summary"]["pypi_html_client_challenge"] == 3
