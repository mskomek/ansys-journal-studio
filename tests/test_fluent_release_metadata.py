"""Source-backed Fluent release and PyFluent version boundaries."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from ansys_journal_studio.core.ansys_lint import LintOptions
from ansys_journal_studio.core.ansys_lint.api import lint_text
from ansys_journal_studio.core.ansys_lint.dialects.fluent import (
    load_tui_catalog,
    load_version_pack,
)
from ansys_journal_studio.core.ansys_lint.sources import get_source

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT / "reports/command-builder/W08/official-source-diff.json"


@pytest.fixture(scope="module")
def w08_report() -> dict:
    return json.loads(EVIDENCE.read_text(encoding="utf-8"))


@pytest.mark.parametrize(
    ("release", "member", "value"),
    [
        ("24.2", "FluentVersion.v242", "24.2.0"),
        ("25.1", "FluentVersion.v251", "25.1.0"),
        ("25.2", "FluentVersion.v252", "25.2.0"),
        ("26.1", "FluentVersion.v261", "26.1.0"),
    ],
)
def test_fluent_release_maps_to_official_pyfluent_enum(release, member, value, w08_report):
    mapping = load_version_pack()["versions"][release]["pyfluent_fluent_version"]
    assert (mapping["member"], mapping["value"]) == (member, value)
    source = get_source(mapping["source_id"])
    assert "launcher_contents.html" in source.url
    assert w08_report["pyfluent_api"]["fluent_target_version_map"][release] == {
        "member": member,
        "value": value,
    }


def test_selected_official_sources_have_direct_http_evidence(w08_report):
    assert w08_report["status"] == "PARTIAL"
    for release in ("24.2", "25.1", "25.2", "26.1"):
        version = w08_report["versions"][release]
        assert set(version["selected_chapters"]) == {
            "meshing-file", "meshing-mesh", "solution-file", "solution-mesh", "solution-solve"
        }
        for page in version["selected_chapters"].values():
            assert page["http_status"] == 200
            assert page["redirected"] is False
            assert len(page["body_sha256"]) == 64
        assert version["migration"]["http_status"] == 200
        assert version["release_notes"]["http_status"] == 200


def test_catalog_lifecycle_metadata_matches_migration_events(w08_report):
    catalog = load_tui_catalog()["commands"]
    for command, entry in catalog.items():
        if "introduced" in entry:
            events = w08_report["versions"][entry["introduced"]]["migration"]["events"]
            assert any(event["change"] == "new" and f"/{event['path']}" == command for event in events)
        if "removed" in entry:
            events = w08_report["versions"][entry["removed"]]["migration"]["events"]
            assert any(event["change"] == "deleted" and f"/{event['path']}" == command for event in events)
        if "availability_source_id" in entry:
            get_source(entry["availability_source_id"])


def test_added_later_command_is_not_silently_accepted_as_older_release():
    result = lint_text(
        "/file/set-tui-version 25.2\n/solve/animate/playback/view-mode\n",
        file_name="release-boundary.jou",
        options=LintOptions(dialect_override="fluent", target_version="25.2"),
    )
    warning = next(d for d in result.diagnostics if d.code == "FLUENT_TUI_ADDED_LATER")
    assert "26.1" in warning.message
    assert warning.source_url.endswith("v261/en/flu_mig/flu_mig_chp_tui.html")
    assert all(d.code != "FLUENT_TUI_UNKNOWN" for d in result.diagnostics)


def test_removed_command_has_release_specific_source_and_replacement():
    result = lint_text(
        "/file/set-tui-version 25.2\n/file/read-case-settings\n",
        file_name="removed-command.jou",
        options=LintOptions(dialect_override="fluent", target_version="25.2"),
    )
    error = next(d for d in result.diagnostics if d.code == "FLUENT_TUI_REMOVED")
    assert "read-case-lightweight" in error.suggested_fix
    assert error.source_url.endswith("v252/en/flu_mig/flu_mig_chp_tui.html")


def test_pyfluent_package_number_is_not_used_as_native_tui_version(w08_report):
    api = w08_report["pyfluent_api"]
    assert api["stable_package_documentation_version"] == "0.45.0"
    assert api["fluent_target_version_map"]["25.2"]["value"] == "25.2.0"
    assert "do not replace native TUI" in api["package_mapping"]
    assert api["source_pages"]["api_reference"]["http_status"] == 200
