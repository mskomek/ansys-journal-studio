"""Synthetic research responses exercise the structural review gate."""

from copy import deepcopy

import pytest

from scripts.research_candidates import inspect_response


def fixture():
    scope = {"product_id": "fluent", "version_id": "25.2", "mode_scope": "unknown",
             "language": "tui"}
    packet = {"packet_id": "test", "scope": scope,
              "commands": [{"command_id": "a", "command_path": "/example"}]}
    record = {**scope, "packet_id": "test", "command_id": "a", "command_path": "/example",
              "kind": "executable", "signature_status": "complete",
              "parameters": [{"name": "n", "type": "integer", "required": True,
                              "default": {"kind": "literal", "value": 0}}],
              "prompt_sequence": ["n"],
              "source_evidence": [{"id": "s", "url": "https://example.org/reference",
                                   "title": "Synthetic reference", "release": "25.2",
                                   "locator": "fixture", "accessed_utc": "2026-12-19",
                                   "access_status": "accessible",
                                   "field_paths": ["command_path", "kind", "prompt_sequence",
                                                   "parameters.n.type", "parameters.n.default"]}]}
    return packet, {"packet_id": "test", "records": [record]}


def test_clean_structure_never_verifies_or_promotes():
    packet, response = fixture()
    result = inspect_response(packet, response)
    assert result["status"] == "REVIEW_REQUIRED"
    assert result["source_verification"] == result["production_promotion"] == "NOT_PERFORMED"


def test_rejects_mismatched_source_and_missing_field():
    packet, response = fixture()
    source = response["records"][0]["source_evidence"][0]
    source["release"] = "24.2"
    result = inspect_response(packet, response)
    assert result["status"] == "INVALID_OR_PARTIAL"
    assert any("release-matched" in error for error in result["findings"][0]["errors"])
    source["release"] = "25.2"
    source["field_paths"].remove("parameters.n.default")
    assert any("literal default" in error
               for error in inspect_response(packet, response)["findings"][0]["errors"])


def test_missing_duplicate_extra_and_malformed_records():
    packet, response = fixture()
    record = response["records"][0]
    extra = {**record, "command_id": "extra"}
    malformed = deepcopy(record)
    malformed["kind"] = []
    malformed["parameters"][0]["default"] = {"kind": []}
    response["records"] = [malformed, record, extra]
    result = inspect_response(packet, response)
    assert len(result["findings"]) == 3
    response["records"] = []
    assert inspect_response(packet, response)["missing_ids"] == ["a"]
    with pytest.raises(ValueError, match="response"):
        inspect_response(packet, [])


def test_source_credentials_are_rejected():
    packet, response = fixture()
    response["records"][0]["source_evidence"][0]["url"] = "https://user@example.org/doc"
    assert inspect_response(packet, response)["status"] == "INVALID_OR_PARTIAL"
