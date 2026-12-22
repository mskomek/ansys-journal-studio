"""Golden acceptance for source-backed commands shipped in the offline packs."""

from copy import deepcopy
import json
from pathlib import Path

from ansys_journal_studio.core.commands.packs import load_catalog
from ansys_journal_studio.core.commands.prompts import has_evidence
from ansys_journal_studio.core.commands.render import render_command

ROOT = Path(__file__).resolve().parents[1]
GOLDEN_PATH = ROOT / "tests/fixtures/shipped_command_render_golden.json"


def test_shipped_complete_signatures_have_source_evidence_and_are_stable():
    commands, _workflows = load_catalog()
    complete = [row for row in commands if row["parameter_status"] == "complete"]
    assert len(complete) == 157

    for command in complete:
        assert command["sources"]
        assert command["field_evidence"]
        assert has_evidence(command, "command_path")
        assert has_evidence(command, "kind")
        assert has_evidence(command, "parameter_status")
        assert has_evidence(command, "prompts")


def test_all_default_renderable_shipped_commands_match_golden_and_keep_evidence():
    commands, _workflows = load_catalog()
    complete = [row for row in commands if row["parameter_status"] == "complete"]
    actual = {row["command_id"]: row for row in complete if render_command(row).ready}
    golden = json.loads(GOLDEN_PATH.read_text(encoding="utf-8"))

    assert golden["schema_version"] == 1
    assert golden["command_count"] == 63
    assert len(actual) == 63
    assert set(actual) == {item["command_id"] for item in golden["commands"]}

    for expected in golden["commands"]:
        command = actual[expected["command_id"]]
        before = deepcopy(command)
        first = render_command(command)
        second = render_command(command)
        assert first == second
        assert command == before
        assert first.text == expected["text"]
        assert first.provenance == expected["provenance"]
        assert command["product_id"] == expected["product_id"]
        assert command["version_id"] == expected["version_id"]
        assert command["language"] == expected["language"]
        assert command["command_path"] == expected["command_path"]
        assert [source["source_id"] for source in command["sources"]] == expected["source_ids"]


def test_unresolved_shipped_commands_fail_closed():
    commands, _workflows = load_catalog()
    documented_partial = []
    unresolved = []
    for command in commands:
        if command["parameter_status"] == "complete":
            continue
        extensions = command.get("extensions", {})
        documented_example = (
            command["parameter_status"] == "partial"
            and (
                extensions.get("tui_inline_form") == "example"
                or extensions.get("documented_subset") is True
            )
        )
        if documented_example:
            documented_partial.append(command)
        else:
            unresolved.append(command)

    assert documented_partial
    assert unresolved
    assert all(not render_command(command).ready for command in unresolved)
    for command in documented_partial:
        result = render_command(command)
        if result.ready:
            assert result.warnings
        else:
            assert any("explicit value required" in error for error in result.errors)

    command = next(row for row in commands if row["parameter_status"] == "complete"
                   and render_command(row).ready)
    command["field_evidence"] = [
        item for item in command["field_evidence"] if item["field"] != "command_path"
    ]
    assert not render_command(command).ready
