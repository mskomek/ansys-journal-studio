"""Check research response structure without promoting or verifying its claims."""

import argparse
import json
from pathlib import Path
from urllib.parse import urlsplit

from ansys_journal_studio.core.commands.validation import TYPES

SCOPE = ("product_id", "version_id", "mode_scope", "language")
KINDS = {"unknown", "executable", "menu", "alias"}
SIGNATURES = {"unknown", "partial", "complete"}
DEFAULTS = {"unknown", "literal", "runtime", "context", "suggested", "required", "none"}


def _source_fields(sources, release, errors):
    fields = set()
    ids = set()
    if not isinstance(sources, list):
        errors.append("source_evidence must be a list")
        return fields
    for source in sources:
        if not isinstance(source, dict):
            errors.append("source evidence must be an object")
            continue
        ident = source.get("id")
        if not isinstance(ident, str) or not ident or ident in ids:
            errors.append("source IDs must be nonempty and unique")
        else:
            ids.add(ident)
        try:
            url = urlsplit(str(source.get("url", "")))
        except ValueError:
            errors.append("invalid source URL")
            continue
        if url.scheme != "https" or not url.netloc or url.username or url.password:
            errors.append("source URL must be public HTTPS without credentials")
        paths = source.get("field_paths", [])
        if not isinstance(paths, list) or any(not isinstance(p, str) or not p for p in paths):
            errors.append("invalid source field paths")
            continue
        if source.get("access_status") == "accessible":
            if (source.get("release") != release or not source.get("title")
                    or not source.get("locator") or not source.get("accessed_utc")):
                errors.append("accessible source requires release-matched metadata")
            else:
                fields.update(paths)
    return fields


def _parameters(record, fields, errors):
    parameters = record.get("parameters", [])
    if not isinstance(parameters, list):
        errors.append("parameters must be a list")
        return
    names = set()
    for parameter in parameters:
        if not isinstance(parameter, dict):
            errors.append("parameter must be an object")
            continue
        name = parameter.get("name")
        if not isinstance(name, str) or not name or name in names:
            errors.append("parameter names must be nonempty and unique")
            continue
        names.add(name)
        default = parameter.get("default", {})
        if (not isinstance(default, dict) or not isinstance(default.get("kind"), str)
                or default["kind"] not in DEFAULTS):
            errors.append(f"{name}: invalid default kind")
        elif default["kind"] == "literal" and default.get("value") is None:
            errors.append(f"{name}: literal default requires a value")
        if record.get("signature_status") == "complete":
            if (not isinstance(parameter.get("type"), str)
                    or parameter["type"] not in TYPES):
                errors.append(f"{name}: complete signature requires a type")
            if type(parameter.get("required")) is not bool:
                errors.append(f"{name}: complete signature requires a required flag")
            if f"parameters.{name}.type" not in fields:
                errors.append(f"{name}: type claim lacks source evidence")
            if isinstance(default, dict) and default.get("kind") == "literal" and (
                f"parameters.{name}.default" not in fields
            ):
                errors.append(f"{name}: literal default lacks source evidence")


def _record_errors(record, expected, scope, packet_id):
    errors = []
    if record.get("packet_id") != packet_id:
        errors.append("packet ID mismatch")
    if any(record.get(key) != scope[key] for key in SCOPE):
        errors.append("scope mismatch")
    if record.get("command_path") != expected["command_path"]:
        errors.append("command path mismatch")
    kind = record.get("kind", "unknown")
    signature = record.get("signature_status", "unknown")
    if not isinstance(kind, str) or kind not in KINDS:
        errors.append("invalid command kind")
    if not isinstance(signature, str) or signature not in SIGNATURES:
        errors.append("invalid signature status")
    fields = _source_fields(record.get("source_evidence", []), scope["version_id"], errors)
    _parameters(record, fields, errors)
    if record.get("signature_status") == "complete":
        sequence = record.get("prompt_sequence")
        if (record.get("kind") != "executable" or not isinstance(sequence, (list, dict))
                or (record.get("parameters") and not sequence)):
            errors.append("complete signature requires executable kind and prompt sequence")
        if not {"command_path", "kind", "prompt_sequence"}.issubset(fields):
            errors.append("complete signature lacks field-level source claims")
    return errors


def inspect_response(packet, response):
    """Return structural findings. A clean result still requires human source review."""
    expected = {row["command_id"]: row for row in packet["commands"]}
    if len(expected) != len(packet["commands"]):
        raise ValueError("duplicate expected command ID")
    if not isinstance(response, dict):
        raise ValueError("response must be an object")
    records = response.get("records")
    if not isinstance(records, list):
        raise ValueError("response records must be a list")
    seen, findings = set(), []
    if response.get("packet_id") != packet["packet_id"]:
        findings.append({"command_id": None, "errors": ["response packet ID mismatch"]})
    for record in records:
        if not isinstance(record, dict) or not isinstance(record.get("command_id"), str):
            findings.append({"command_id": None, "errors": ["invalid response record"]})
            continue
        ident = record["command_id"]
        if ident in seen:
            findings.append({"command_id": ident, "errors": ["duplicate response ID"]})
            continue
        seen.add(ident)
        if ident not in expected:
            findings.append({"command_id": ident, "errors": ["unexpected response ID"]})
            continue
        errors = _record_errors(record, expected[ident], packet["scope"], packet["packet_id"])
        if errors:
            findings.append({"command_id": ident, "errors": errors})
    missing = sorted(set(expected) - seen)
    return {
        "packet_id": packet["packet_id"],
        "expected_count": len(expected),
        "returned_count": len(records),
        "missing_ids": missing,
        "findings": findings,
        "status": "INVALID_OR_PARTIAL" if findings or missing else "REVIEW_REQUIRED",
        "source_verification": "NOT_PERFORMED",
        "production_promotion": "NOT_PERFORMED",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--packet", type=Path, required=True)
    parser.add_argument("--response", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    packet = json.loads(args.packet.read_text(encoding="utf-8"))
    response = json.loads(args.response.read_text(encoding="utf-8"))
    report = inspect_response(packet, response)
    args.out.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return 0 if report["status"] == "REVIEW_REQUIRED" else 1


if __name__ == "__main__":
    raise SystemExit(main())
