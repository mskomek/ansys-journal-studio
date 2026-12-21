import pytest

from ansys_journal_studio.core.commands.workflows import ordered_stages, project_workflows


def fixture():
    scope = {"product_id": "fixture", "version_id": "1", "mode_scope": "test"}
    commands = [{**scope, "command_id": ident} for ident in ("a", "b", "unknown")]
    pack = {**scope, "id": "flow", "sources": [{"source_id": "test",
             "url": "https://example.org", "release": "1", "level": "documented",
             "locator": "synthetic fixture", "accessed_utc": "2026-12-19"}],
            "stages": [{"id": "last", "commands": ["b"], "source_id": "test",
                        "prerequisites": [{"alternatives": ["first"], "source_id": "test"}]},
                       {"id": "first", "commands": ["a"], "source_id": "test"}]}
    return commands, pack


def test_order_and_unknown_membership():
    commands, pack = fixture()
    views, unknown = project_workflows(commands, [pack])
    assert [stage["id"] for stage in views[0]["stages"]] == ["first", "last"]
    assert [row["command_id"] for row in unknown] == ["unknown"]
    second = {**pack, "id": "other"}
    _, unknown = project_workflows(commands, [pack, second])
    assert len(unknown) == 1


def test_cycle_and_missing_evidence_rejected():
    _, pack = fixture()
    pack["edges"] = [{"before": "last", "after": "first", "source_id": "test"}]
    with pytest.raises(ValueError, match="cyclic"):
        ordered_stages(pack)
    pack["edges"][0]["source_id"] = "missing"
    with pytest.raises(ValueError, match="source"):
        ordered_stages(pack)


def test_scope_and_missing_membership():
    commands, pack = fixture()
    commands[0]["version_id"] = "2"
    with pytest.raises(ValueError, match="scope"):
        project_workflows(commands, [pack])


def test_workflow_rejects_unmatched_source_release():
    _, pack = fixture()
    pack["sources"][0]["release"] = "2"
    with pytest.raises(ValueError, match="release-matched"):
        ordered_stages(pack)


def test_shared_command_requires_explicit_sourced_membership():
    commands, pack = fixture()
    commands[0]["mode_scope"] = "unknown"
    with pytest.raises(ValueError, match="scope"):
        project_workflows(commands, [pack])
    stage = pack["stages"][1]
    stage["shared_commands"] = ["a"]
    assert project_workflows(commands, [pack])[0][0]["stages"][0]["commands"][0] == commands[0]
    stage["source_id"] = "missing"
    with pytest.raises(ValueError, match="source"):
        project_workflows(commands, [pack])
    commands[0]["mode_scope"] = "all"
    stage["source_id"] = "test"
    assert project_workflows(commands, [pack])[0][0]["stages"][0]["commands"][0] == commands[0]


def test_command_source_map_requires_a_member_and_pack_source():
    _, pack = fixture()
    stage = pack["stages"][0]
    stage["command_sources"] = {"b": "test"}
    assert ordered_stages(pack)[-1]["command_sources"] == {"b": "test"}

    stage["command_sources"] = {"unknown": "test"}
    with pytest.raises(ValueError, match="command source"):
        ordered_stages(pack)
    stage["command_sources"] = {"b": "missing"}
    with pytest.raises(ValueError, match="command source"):
        ordered_stages(pack)
