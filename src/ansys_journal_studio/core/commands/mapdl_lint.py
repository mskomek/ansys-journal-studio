"""Check literal values in simple, source-backed MAPDL command lines."""

import math
import re

from ansys_journal_studio.core.ansys_lint.model import Confidence, Diagnostic, Severity
from .prompts import has_evidence
from .values import validate_value

COMMAND = re.compile(r"[*/]?[A-Za-z][A-Za-z0-9]*")
NUMBER = re.compile(r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[EeDd][+-]?\d+)?", re.I)
VALUE = re.compile(
    r"(?:\d+[A-Za-z][A-Za-z0-9_]*|[A-Za-z][A-Za-z0-9_]*|"
    r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[EeDd][+-]?\d+)?)"
)
CONTROL = re.compile(r"^\s*(?:\*IF|\*DO|\*DOWHILE|\*USE|/INPUT)(?:\s*,|\s*$)", re.I)


def _ordered_parameters(row):
    if (row.get("product_id") != "mechanical-apdl" or row.get("language") != "apdl"
            or row.get("kind") != "executable" or row.get("parameter_status") != "complete"
            or row.get("verification_status") not in ("documented", "runtime")
            or row.get("extensions", {}).get("apdl_rule")
            or not has_evidence(row, "prompts") or not has_evidence(row, "command_path")):
        return None
    nodes = {node["id"]: node for node in row.get("prompts", [])}
    params = {p["name"]: p for p in row["parameters"]}
    ordered, cursor, seen = [], row.get("prompt_start"), set()
    while cursor in nodes and cursor not in seen:
        seen.add(cursor)
        node = nodes[cursor]
        if node.get("branches") or node.get("repeat") or node["parameter"] not in params:
            return None
        name = node["parameter"]
        if not has_evidence(row, f"parameters.{name}.type"):
            return None
        ordered.append(params[name])
        cursor = node.get("next")
    return ordered if not cursor and len(ordered) == len(params) else None


def check_mapdl_lines(text, records, *, version, file_path=""):
    lines = text.splitlines()
    if any(CONTROL.match(line) for line in lines):
        return []
    eligible = {}
    for row in records:
        if row.get("version_id") != version:
            continue
        parameters = _ordered_parameters(row)
        if parameters is not None:
            eligible[row["command_path"].upper()] = (row, parameters)
    findings = []
    for number, line in enumerate(lines, 1):
        if any(char in line for char in ('"', "'", "%", "$", "&", "(", ")")):
            continue
        code = line.split("!", 1)[0]
        parts = code.split(",")
        command = parts[0].strip().upper()
        if not COMMAND.fullmatch(command) or command not in eligible:
            continue
        if any(part.strip() and not VALUE.fullmatch(part.strip()) for part in parts[1:]):
            continue
        row, parameters = eligible[command]
        offset = len(parts[0]) + 1
        for parameter, raw in zip(parameters, parts[1:], strict=False):
            token = raw.strip()
            column = offset + len(raw) - len(raw.lstrip()) + 1
            offset += len(raw) + 1
            if not token:
                continue
            problem = _literal_problem(parameter, token, row)
            if not problem:
                continue
            evidence = next(e for e in row["field_evidence"]
                            if e["field"] == f"parameters.{parameter['name']}.type")
            source = next(s for s in row["sources"] if s["source_id"] == evidence["source_id"])
            findings.append(Diagnostic(
                code="COMMAND_VALUE_INVALID", severity=Severity.WARNING,
                message=f"{parameter['name']}: {problem}", line=number, column=column,
                file_path=file_path, product="mechanical-apdl", dialect="mapdl",
                detected_version=version, confidence=Confidence.MEDIUM,
                source_id=source["source_id"], source_url=source["url"],
                source_title=source.get("title", ""), is_heuristic=True,
                explanation="Static check of a documented literal argument.",
            ))
    return findings


def _literal_problem(parameter, token, row):
    kind = parameter["type"]
    if kind == "enum":
        field = f"parameters.{parameter['name']}.choices"
        choices = parameter.get("choices", [])
        if not choices or not has_evidence(row, field):
            return None
        if all(type(choice) is int for choice in choices):
            if not NUMBER.fullmatch(token):
                return None
            value = float(token.replace("D", "E").replace("d", "e"))
            if not math.isfinite(value):
                return "value is outside the documented choices"
            nearest = round(value)
            if abs(value - nearest) == 0.5:
                return None
            return "value is outside the documented choices" if nearest not in choices else None
        if all(isinstance(choice, str) and choice for choice in choices):
            if not NUMBER.fullmatch(token) and not re.fullmatch(r"\d+[A-Za-z][A-Za-z0-9_]*", token):
                return None
            allowed = {choice.casefold() for choice in choices}
            return None if token.casefold() in allowed else "value is outside the documented choices"
        return None
    if not NUMBER.fullmatch(token):
        return None
    if kind not in ("integer", "decimal"):
        return None
    if kind == "integer":
        value = float(token.replace("D", "E").replace("d", "e"))
        if not math.isfinite(value):
            return None
        rounded = round(value)
        if abs(value - rounded) == 0.5:
            return None
        value = rounded
    else:
        value = float(token.replace("D", "E").replace("d", "e"))
    if not has_evidence(row, f"parameters.{parameter['name']}.constraints"):
        return None
    return validate_value(parameter, value)
