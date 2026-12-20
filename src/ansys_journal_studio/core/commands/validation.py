"""Deterministic validation of offline command records."""

import math
from urllib.parse import urlsplit

KINDS = {"executable", "menu", "alias", "unknown"}
TYPES = {"integer", "decimal", "enum", "boolean", "token", "string", "path",
         "list", "vector", "expression", "reference"}
DEFAULTS = {"literal", "runtime", "context", "suggested", "required", "unknown", "none"}
FIELDS = {"command_id", "product_id", "version_id", "mode_scope", "language", "command_path",
          "kind", "parameter_status", "parameters", "prompts", "prompt_start", "workflows",
          "sources", "field_evidence", "dependencies", "preconditions", "headless_compatibility",
          "verification_status", "extensions", "legacy"}


def _value_matches(kind, value):
    if kind == "integer":
        return type(value) is int
    if kind == "decimal":
        return type(value) is int or (type(value) is float and math.isfinite(value))
    if kind == "boolean":
        return type(value) is bool
    if kind in {"list", "vector"}:
        return isinstance(value, list)
    if kind == "enum":
        return type(value) in (str, int, bool)
    return isinstance(value, str)


def _constraints(parameter, name, errors):
    limits = parameter.get("constraints", {})
    if not isinstance(limits, dict):
        errors.append(f"{name}: constraints must be an object")
        return
    for key in ("min", "max"):
        if key in limits and not _value_matches("decimal", limits[key]):
            errors.append(f"{name}: invalid {key}")
    for key in ("min_length", "max_length"):
        if key in limits and (type(limits[key]) is not int or limits[key] < 0):
            errors.append(f"{name}: invalid {key}")
    if "item_type" in limits and limits["item_type"] not in (
        "integer", "decimal", "boolean", "string", "path", "token", "reference"
    ):
        errors.append(f"{name}: invalid item type")
    if "integer_ranges" in limits:
        ranges = limits["integer_ranges"]
        if (parameter.get("type") != "integer" or not isinstance(ranges, list) or not ranges
                or any(not isinstance(r, list) or len(r) != 2 or type(r[0]) is not int
                       or (r[1] is not None and (type(r[1]) is not int or r[1] < r[0]))
                       for r in ranges)):
            errors.append(f"{name}: invalid integer ranges")


def _parameters(row, errors):
    parameters = row.get("parameters")
    if not isinstance(parameters, list):
        errors.append("parameters must be a list")
        return set()
    names = set()
    for parameter in parameters:
        if not isinstance(parameter, dict):
            errors.append("parameter must be an object")
            continue
        name, kind = parameter.get("name"), parameter.get("type")
        if not isinstance(name, str) or not name or name in names:
            errors.append("parameter names must be nonempty and unique")
            continue
        names.add(name)
        _constraints(parameter, name, errors)
        if not isinstance(kind, str) or kind not in TYPES or type(parameter.get("required")) is not bool:
            errors.append(f"{name}: invalid type or required flag")
        default = parameter.get("default", {})
        if not isinstance(default, dict) or not isinstance(default.get("kind"), str) or default["kind"] not in DEFAULTS:
            errors.append(f"{name}: invalid default kind")
            continue
        if default["kind"] in {"literal", "suggested"}:
            if (not isinstance(kind, str) or "value" not in default
                    or not _value_matches(kind, default["value"])):
                errors.append(f"{name}: invalid default value")
        elif "value" in default:
            errors.append(f"{name}: this default kind cannot carry a value")
        if default["kind"] == "required" and not parameter.get("required"):
            errors.append(f"{name}: required default on optional parameter")
        if kind == "enum":
            choices = parameter.get("choices")
            if not isinstance(choices, list) or not choices:
                errors.append(f"{name}: enum requires choices")
            elif "value" in default and not any(
                type(default["value"]) is type(choice) and default["value"] == choice
                for choice in choices
            ):
                errors.append(f"{name}: default is outside choices")
    return names


def _prompts(row, names, errors):
    prompts = row.get("prompts", [])
    if not isinstance(prompts, list):
        errors.append("prompts must be a list")
        return
    nodes = {}
    for prompt in prompts:
        if not isinstance(prompt, dict):
            errors.append("prompt must be an object")
            continue
        ident = prompt.get("id")
        if not isinstance(ident, str) or not ident or ident in nodes:
            errors.append("prompt IDs must be nonempty and unique")
            continue
        nodes[ident] = prompt
        if not isinstance(prompt.get("parameter"), str) or prompt["parameter"] not in names:
            errors.append(f"{ident}: unknown parameter")
        if "repeat" in prompt and type(prompt["repeat"]) is not bool:
            errors.append(f"{ident}: invalid repeat flag")
    start = row.get("prompt_start")
    if not nodes:
        if start:
            errors.append("prompt_start without prompts")
        return
    if not isinstance(start, str) or start not in nodes:
        errors.append("invalid prompt_start")
        return
    visiting, visited = set(), set()

    def visit(ident):
        if ident in visiting:
            errors.append("cyclic prompt graph")
            return
        if ident in visited:
            return
        if ident not in nodes:
            errors.append(f"unknown prompt target: {ident}")
            return
        visiting.add(ident)
        node = nodes[ident]
        branches = node.get("branches", {})
        if not isinstance(branches, dict):
            errors.append("prompt branches must be an object")
            branches = {}
        targets = list(branches.values())
        if node.get("next"):
            targets.append(node["next"])
        for target in targets:
            if target == "":
                continue
            if isinstance(target, str):
                visit(target)
            else:
                errors.append("prompt target must be a string")
        visiting.remove(ident)
        visited.add(ident)

    visit(start)
    if visited != set(nodes):
        errors.append("unreachable prompt nodes")


def _sources(row, errors):
    sources = row.get("sources", [])
    if not isinstance(sources, list):
        errors.append("sources must be a list")
        return
    ids = set()
    for source in sources:
        if not isinstance(source, dict):
            errors.append("source must be an object")
            continue
        ident = source.get("source_id")
        try:
            url = urlsplit(str(source.get("url", "")))
        except ValueError:
            errors.append("invalid source URL")
            continue
        if not isinstance(ident, str) or not ident or ident in ids:
            errors.append("source IDs must be nonempty and unique")
        else:
            ids.add(ident)
        if url.scheme != "https" or not url.netloc or not source.get("release"):
            errors.append("source requires HTTPS URL and release")
    evidence = row.get("field_evidence", [])
    if not isinstance(evidence, list):
        errors.append("field_evidence must be a list")
        return
    for item in evidence:
        if (not isinstance(item, dict) or not isinstance(item.get("source_id"), str)
                or item["source_id"] not in ids or not item.get("field")):
            errors.append("invalid field evidence reference")
        elif item.get("level") not in ("documented", "runtime") or not item.get("locator"):
            errors.append("field evidence requires level and locator")
    parameters = row.get("parameters")
    for parameter in parameters if isinstance(parameters, list) else []:
        if isinstance(parameter, dict):
            refs = parameter.get("source_ids", [])
            if not isinstance(refs, list) or any(
                not isinstance(ident, str) or ident not in ids for ident in refs
            ):
                errors.append("parameter references an unknown source")
    if row.get("verification_status") in ("documented", "runtime") and not evidence:
        errors.append("verified command requires field evidence")
    if row.get("verification_status") == "runtime" and not any(
        isinstance(item, dict) and item.get("level") == "runtime" for item in evidence
    ):
        errors.append("runtime verification requires runtime evidence")


def validate_command(row: dict) -> list[str]:
    if not isinstance(row, dict):
        return ["command must be an object"]
    errors = []
    if set(row) - FIELDS:
        errors.append("unknown fields must be placed in extensions")
    for key in ("command_id", "product_id", "version_id", "mode_scope", "language", "command_path"):
        if not isinstance(row.get(key), str) or not row[key]:
            errors.append(f"{key} must be a nonempty string")
    for key, allowed in (
        ("kind", KINDS), ("parameter_status", {"unknown", "partial", "complete"}),
        ("verification_status", {"unknown", "documented", "runtime"}),
    ):
        if not isinstance(row.get(key), str) or row[key] not in allowed:
            errors.append(f"invalid {key}")
    names = _parameters(row, errors)
    _prompts(row, names, errors)
    _sources(row, errors)
    return errors


def validate_registry(registry: dict) -> list[str]:
    if registry.get("schema_version") != 2 or not isinstance(registry.get("commands"), list):
        return ["expected a version-two registry with commands"]
    errors, ids = [], set()
    for row in registry["commands"]:
        for error in validate_command(row):
            errors.append(f"{row.get('command_id', '?') if isinstance(row, dict) else '?'}: {error}")
        ident = row.get("command_id") if isinstance(row, dict) else None
        if not isinstance(ident, str):
            continue
        if ident in ids:
            errors.append(f"duplicate command ID: {ident}")
        ids.add(ident)
    return errors
