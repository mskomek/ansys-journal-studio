import pytest

from scripts.research_prompt import build_prompt, public_packet


def fixture():
    return {
        "packet_id": "research-abcdef012345-0001",
        "scope": {"product_id": "fluent", "version_id": "25.2", "mode_scope": "unknown",
                  "language": "tui", "private_note": "excluded"},
        "commands": [{"command_id": "fluent.example", "command_path": "/file/example",
                      "private_note": "excluded"}],
        "private_note": "excluded",
    }


def test_prompt_contains_only_public_packet_fields():
    packet = fixture()
    assert "private_note" not in str(public_packet(packet))
    prompt = build_prompt(packet)
    assert "/file/example" in prompt
    assert "ansyshelp.ansys.com" in prompt
    assert "private_note" not in prompt


def test_rejects_multiline_command_path():
    packet = fixture()
    packet["commands"][0]["command_path"] = "/file/example\nprivate"
    with pytest.raises(ValueError, match="public command"):
        build_prompt(packet)
