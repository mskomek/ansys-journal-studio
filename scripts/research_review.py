"""Track manual field reviews against an immutable research response."""

import argparse
import hashlib
import json
from pathlib import Path

if __package__:
    from .research_candidates import inspect_response
else:
    from research_candidates import inspect_response


def digest(value):
    data = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(data.encode("utf-8")).hexdigest()


def required_fields(record):
    fields = {"command_path"}
    if record.get("kind", "unknown") != "unknown":
        fields.add("kind")
    if record.get("signature_status") == "complete":
        fields.update(("prompt_sequence", "parameters"))
    for source in record.get("source_evidence", []):
        fields.update(source.get("field_paths", []))
    for parameter in record.get("parameters", []):
        name = parameter["name"]
        for field in ("type", "required"):
            if parameter.get(field) not in (None, "unknown"):
                fields.add(f"parameters.{name}.{field}")
        if parameter.get("default", {}).get("kind") != "unknown":
            fields.add(f"parameters.{name}.default")
        for field in ("units", "constraints", "choices"):
            if field in parameter:
                fields.add(f"parameters.{name}.{field}")
    return fields


def review_template(packet, response):
    structural = inspect_response(packet, response)
    if structural["status"] != "REVIEW_REQUIRED":
        raise ValueError("resolve structural findings before preparing a review")
    entries = []
    for record in response["records"]:
        for field in sorted(required_fields(record)):
            entries.append({"command_id": record["command_id"], "field": field,
                            "source_id": None, "source_url": None, "source_release": None,
                            "locator": None, "reviewed_utc": None, "decision": "pending",
                            "source_role": None, "rights_status": None, "note": ""})
    return {"packet_sha256": digest(packet), "response_sha256": digest(response),
            "entries": entries}


def check_review(packet, response, review):
    """Check review bookkeeping. Source truth still requires manual inspection."""
    template = review_template(packet, response)
    if (not isinstance(review, dict) or review.get("packet_sha256") != template["packet_sha256"]
            or review.get("response_sha256") != template["response_sha256"]):
        raise ValueError("review does not match packet and response")
    entries = review.get("entries")
    if not isinstance(entries, list):
        raise ValueError("review entries must be a list")
    expected = {(e["command_id"], e["field"]) for e in template["entries"]}
    sources = {(r["command_id"], s["id"]): s for r in response["records"]
               for s in r.get("source_evidence", []) if isinstance(s, dict) and "id" in s}
    resolved, findings = set(), []
    for record in response["records"]:
        if record.get("conflicts"):
            findings.append(f"unresolved source conflicts: {record['command_id']}")
    for entry in entries:
        if not isinstance(entry, dict):
            findings.append("invalid review entry")
            continue
        key = (entry.get("command_id"), entry.get("field"))
        if not all(isinstance(v, str) for v in key) or key not in expected:
            findings.append("unexpected review field")
            continue
        if key in resolved:
            findings.append(f"duplicate review: {key[0]} {key[1]}")
            continue
        resolved.add(key)
        if entry.get("decision") != "confirmed":
            findings.append(f"unconfirmed: {key[0]} {key[1]}")
            continue
        source_id = entry.get("source_id")
        source = sources.get((key[0], source_id)) if isinstance(source_id, str) else None
        if (not source or source.get("access_status") != "accessible"
                or key[1] not in source.get("field_paths", [])
                or entry.get("source_url") != source.get("url")
                or entry.get("source_release") != source.get("release")
                or entry.get("locator") != source.get("locator")
                or entry.get("source_role") not in ("primary", "secondary")
                or entry.get("rights_status") not in (
                    "unverified", "local_only", "permission_confirmed", "restricted"
                )
                or not entry.get("reviewed_utc") or not entry.get("note")):
            findings.append(f"review evidence mismatch: {key[0]} {key[1]}")
    for ident, field in sorted(expected - resolved):
        findings.append(f"missing review: {ident} {field}")
    return {"status": "INCOMPLETE" if findings else "REVIEW_RECORDED",
            "findings": findings, "production_promotion": "NOT_PERFORMED"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--packet", type=Path, required=True)
    parser.add_argument("--response", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--template", action="store_true")
    group.add_argument("--review", type=Path)
    args = parser.parse_args()
    packet = json.loads(args.packet.read_text(encoding="utf-8"))
    response = json.loads(args.response.read_text(encoding="utf-8"))
    if args.template:
        result = review_template(packet, response)
    else:
        review = json.loads(args.review.read_text(encoding="utf-8"))
        result = check_review(packet, response, review)
    args.out.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return 1 if result.get("status") == "INCOMPLETE" else 0


if __name__ == "__main__":
    raise SystemExit(main())
