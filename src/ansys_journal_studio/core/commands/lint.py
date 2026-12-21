"""Optional source-backed checks for simple Fluent command lines."""

import re
from functools import lru_cache

from ansys_journal_studio.core.ansys_lint.api import lint_text
from ansys_journal_studio.core.ansys_lint.model import Confidence, Diagnostic, Severity
from .mapdl_lint import check_mapdl_lines
from .packs import load_pack
from .prompts import has_evidence
from .values import validate_value

TOKEN = re.compile(r'"[^"\\\r\n]*"|[^\s(),;"\\]+')


def _tokens(line):
    result, end = [], 0
    for match in TOKEN.finditer(line):
        if line[end:match.start()].strip():
            return None
        result.append((match.group(), match.start() + 1))
        end = match.end()
    return result if not line[end:].strip() else None


def _parse(kind, token):
    if kind == "integer":
        return int(token)
    if kind == "decimal":
        return float(token)
    if kind == "boolean":
        if token not in ("yes", "no"):
            raise ValueError("expected yes or no")
        return token == "yes"
    if kind in ("string", "path"):
        return token[1:-1] if token.startswith('"') and token.endswith('"') else token
    if kind in ("token", "enum"):
        return token
    raise ValueError("unsupported type")


def check_command_lines(text, records, *, version, mode, file_path=""):
    eligible = {}
    for row in records:
        if (row.get("product_id") != "fluent" or row.get("language") != "tui"
                or row.get("version_id") != version or row.get("mode_scope") not in (mode, "all")
                or row.get("kind") != "executable" or row.get("parameter_status") != "complete"
                or row.get("verification_status") not in ("documented", "runtime")
                or not has_evidence(row, "extensions.single_line")
                or row.get("extensions", {}).get("single_line") is not True
                or not has_evidence(row, "prompts") or not has_evidence(row, "command_path")):
            continue
        # Only simple positional graphs are safe to check without session state.
        nodes = {node["id"]: node for node in row.get("prompts", [])}
        ordered, cursor, seen = [], row.get("prompt_start"), set()
        while cursor in nodes and cursor not in seen:
            seen.add(cursor)
            node = nodes[cursor]
            if node.get("branches") or node.get("repeat"):
                break
            ordered.append(node["parameter"])
            cursor = node.get("next")
        if cursor or len(ordered) != len(row["parameters"]):
            continue
        params = {p["name"]: p for p in row["parameters"]}
        if any(not has_evidence(row, f"parameters.{name}.type") for name in ordered):
            continue
        eligible[row["command_path"]] = (row, [params[name] for name in ordered])
    diagnostics = []
    lines = text.splitlines()
    for number, line in enumerate(lines, 1):
        tokens = _tokens(line)
        if not tokens or tokens[0][0] not in eligible:
            continue
        row, parameters = eligible[tokens[0][0]]
        if len(tokens) - 1 != len(parameters):
            following = next((part.strip() for part in lines[number:] if part.strip()
                              and not part.lstrip().startswith(";")), "")
            missing = parameters[len(tokens) - 1:]
            if (len(tokens) - 1 < len(parameters) and (not following or following.startswith("/"))
                    and any(p["required"] and p["default"]["kind"] == "required"
                            and has_evidence(row, f"parameters.{p['name']}.required")
                            and has_evidence(row, f"parameters.{p['name']}.default")
                            for p in missing)):
                evidence = next(item for item in row["field_evidence"] if item["field"] == "prompts")
                source = next(item for item in row["sources"]
                              if item["source_id"] == evidence["source_id"])
                diagnostics.append(Diagnostic(
                    code="COMMAND_ARGUMENT_MISSING", severity=Severity.INFO,
                    message="A required argument may be missing.", line=number,
                    column=len(line) + 1, file_path=file_path, product="fluent",
                    dialect="fluent", detected_version=version, confidence=Confidence.LOW,
                    source_id=source["source_id"], source_url=source["url"], is_heuristic=True,
                    explanation="Session state and prompt continuations require manual review.",
                ))
            continue
        for parameter, (token, column) in zip(parameters, tokens[1:], strict=True):
            try:
                value = _parse(parameter["type"], token)
                checked = parameter if has_evidence(
                    row, f"parameters.{parameter['name']}.constraints"
                ) else {**parameter, "constraints": {}}
                problem = validate_value(checked, value)
            except (ValueError, OverflowError):
                problem = "invalid value"
            if problem:
                evidence = next(item for item in row["field_evidence"]
                                if item["field"] == f"parameters.{parameter['name']}.type")
                source = next(item for item in row["sources"]
                              if item["source_id"] == evidence["source_id"])
                diagnostics.append(Diagnostic(
                    code="COMMAND_VALUE_INVALID", severity=Severity.WARNING,
                    message=f"{parameter['name']}: {problem}", line=number, column=column,
                    file_path=file_path, product="fluent", dialect="fluent",
                    detected_version=version, confidence=Confidence.MEDIUM,
                    source_id=source["source_id"], source_url=source["url"],
                    source_title=source.get("title", ""), is_heuristic=True,
                    explanation="Static check of a documented single-line prompt.",
                ))
    return diagnostics


def lint_with_registry(text, *, options, records, mode, file_name=""):
    result = lint_text(text, file_name=file_name, options=options)
    if result.detection.dialect == "fluent":
        result.diagnostics.extend(check_command_lines(
            text, records, version=options.target_version, mode=mode, file_path=file_name
        ))
    elif result.detection.dialect == "mapdl":
        result.diagnostics.extend(check_mapdl_lines(
            text, records, version=options.target_version, file_path=file_name
        ))
    return result


@lru_cache(maxsize=4)
def _fluent_records(version):
    try:
        return load_pack("fluent", version)["commands"]
    except FileNotFoundError:
        return []


@lru_cache(maxsize=4)
def _mapdl_records(version):
    try:
        return load_pack("mechanical-apdl", version)["commands"]
    except FileNotFoundError:
        return []


def apply_shipped_checks(result, text, *, version, mode="all"):
    if result.detection.dialect == "fluent":
        result.diagnostics.extend(check_command_lines(
            text, _fluent_records(version), version=version, mode=mode, file_path=result.file_path
        ))
    elif result.detection.dialect == "mapdl":
        result.diagnostics.extend(check_mapdl_lines(
            text, _mapdl_records(version), version=version, file_path=result.file_path
        ))
    return result
