from copy import deepcopy

import pytest

from scripts.research_review import check_review, review_template


def fixture():
    scope = {"product_id": "fluent", "version_id": "25.2", "mode_scope": "unknown",
             "language": "tui"}
    packet = {"packet_id": "test", "scope": scope,
              "commands": [{"command_id": "a", "command_path": "/example"}]}
    source = {"id": "s", "url": "https://example.org/doc", "release": "25.2",
              "title": "Synthetic", "locator": "fixture", "accessed_utc": "2026-12-19",
              "access_status": "accessible",
              "field_paths": ["command_path", "kind", "prompt_sequence", "parameters",
                              "parameters.n.type", "parameters.n.required", "parameters.n.default"]}
    record = {**scope, "packet_id": "test", "command_id": "a", "command_path": "/example",
              "kind": "executable", "signature_status": "complete", "prompt_sequence": ["n"],
              "parameters": [{"name": "n", "type": "integer", "required": True,
                              "default": {"kind": "literal", "value": 0}}],
              "source_evidence": [source]}
    return packet, {"packet_id": "test", "records": [record]}


def attest(packet, response):
    review = review_template(packet, response)
    source = response["records"][0]["source_evidence"][0]
    for entry in review["entries"]:
        entry.update(source_id=source["id"], source_url=source["url"],
                     source_release=source["release"], locator=source["locator"],
                     reviewed_utc="2026-12-19", decision="confirmed", source_role="primary",
                     rights_status="unverified", note="Synthetic test")
    return review


def test_pending_and_attested_reviews_never_promote():
    packet, response = fixture()
    assert check_review(packet, response, review_template(packet, response))["status"] == "INCOMPLETE"
    result = check_review(packet, response, attest(packet, response))
    assert result["status"] == "REVIEW_RECORDED"
    assert result["production_promotion"] == "NOT_PERFORMED"


def test_changed_response_and_mismatched_source_are_rejected():
    packet, response = fixture()
    review = attest(packet, response)
    changed = deepcopy(response)
    changed["records"][0]["parameters"][0]["default"]["value"] = 1
    with pytest.raises(ValueError, match="does not match"):
        check_review(packet, changed, review)
    review["entries"][0]["source_url"] = "https://example.org/other"
    assert check_review(packet, response, review)["status"] == "INCOMPLETE"


def test_conflicting_claims_block_review():
    packet, response = fixture()
    response["records"][0]["conflicts"] = ["Synthetic conflict"]
    assert check_review(packet, response, attest(packet, response))["status"] == "INCOMPLETE"


def test_review_records_rights_without_assuming_permission():
    packet, response = fixture()
    review = attest(packet, response)
    review["entries"][0]["rights_status"] = None
    assert check_review(packet, response, review)["status"] == "INCOMPLETE"
