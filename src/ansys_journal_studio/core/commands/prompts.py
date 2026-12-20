"""Resolve an explicitly documented prompt graph."""

import json

from .values import validate_value


def has_evidence(command: dict, field: str) -> bool:
    return any(item.get("field") == field and item.get("level") in ("documented", "runtime")
               for item in command.get("field_evidence", []))


def resolve_prompts(command: dict, supplied: dict) -> tuple[list, dict, list[str]]:
    parameters = {item["name"]: item for item in command["parameters"]}
    nodes = {item["id"]: item for item in command.get("prompts", [])}
    errors = [f"unknown parameter: {name}" for name in supplied if name not in parameters]
    values, provenance = [], {}
    contiguous = command.get("extensions", {}).get("contiguous_fields", [])
    gap = False
    if contiguous and not has_evidence(command, "extensions.contiguous_fields"):
        return [], {}, ["contiguous field order is not documented"]
    cursor = command.get("prompt_start")
    while cursor and not errors:
        node = nodes[cursor]
        name = node["parameter"]
        parameter = parameters[name]
        if not has_evidence(command, f"parameters.{name}.type"):
            errors.append(f"{name}: type evidence missing")
            break
        fixed = command.get("extensions", {}).get("fixed_arguments", {})
        if not isinstance(fixed, dict):
            errors.append("fixed arguments must be an object")
            break
        if name in fixed:
            if not has_evidence(command, f"parameters.{name}.fixed"):
                errors.append(f"{name}: fixed argument evidence missing")
                break
            if name in supplied and (type(supplied[name]) is not type(fixed[name])
                                     or supplied[name] != fixed[name]):
                errors.append(f"{name}: value must match the documented fixed argument")
                break
            value, origin = fixed[name], "documented fixed argument"
        elif name in supplied:
            value, origin = supplied[name], "user"
        elif (command["language"] == "aqwa-record" and not parameter["required"]
              and parameter["default"]["kind"] == "none"
              and has_evidence(command, f"parameters.{name}.omission") and not node.get("branches")):
            provenance[name] = "omitted"
            values.append((parameter, None, False))
            cursor = node.get("next")
            continue
        elif (command["language"] == "apdl" and not parameter["required"]
              and has_evidence(command, f"parameters.{name}.omission")
              and not node.get("branches")):
            provenance[name] = "omitted"
            gap = gap or name in contiguous
            values.append((parameter, None, False))
            cursor = node.get("next")
            continue
        elif (command["language"] == "icem-tcl" and not parameter["required"]
              and has_evidence(command, f"parameters.{name}.omission") and not node.get("branches")):
            provenance[name] = "omitted"
            gap = gap or name in contiguous
            values.append((parameter, None, False))
            cursor = node.get("next")
            continue
        elif (command["language"] == "system-coupling" and not parameter["required"]
              and has_evidence(command, f"parameters.{name}.omission")
              and not node.get("branches")):
            provenance[name] = "omitted"
            cursor = node.get("next")
            continue
        elif (command["language"] == "cfd-post" and not parameter["required"]
              and has_evidence(command, f"parameters.{name}.omission")
              and not node.get("branches")):
            provenance[name] = "omitted"
            cursor = node.get("next")
            continue
        elif (command["language"] == "turbo-grid-ccl" and not parameter["required"]
              and has_evidence(command, f"parameters.{name}.omission") and not node.get("branches")):
            provenance[name] = "omitted"
            cursor = node.get("next")
            continue
        elif (command["language"] == "python"
              and command.get("extensions", {}).get("call_style") == "keyword"
              and not parameter["required"] and not node.get("branches")
              and has_evidence(command, f"parameters.{name}.omission")):
            provenance[name] = "omitted"
            cursor = node.get("next")
            continue
        else:
            default = parameter["default"]
            if default["kind"] != "literal" or not has_evidence(
                command, f"parameters.{name}.default"
            ):
                errors.append(f"{name}: explicit value required")
                break
            value, origin = default["value"], "documented literal"
        if name in contiguous and gap:
            errors.append(f"{name}: preceding list fields must be supplied")
            break
        problem = validate_value(parameter, value)
        if problem:
            errors.append(f"{name}: {problem}")
            break
        values.append((parameter, value, bool(node.get("repeat"))))
        provenance[name] = origin
        branches = node.get("branches", {})
        branch = json.dumps(value, ensure_ascii=False, separators=(",", ":"))
        cursor = branches.get(branch, node.get("next"))
        if branches and not cursor and branch not in branches:
            errors.append(f"{name}: no documented branch")
    unused = (set(supplied) & set(parameters)) - set(provenance)
    if unused and not errors:
        errors.append("values supplied for inactive prompts: " + ", ".join(sorted(unused)))
    return values, provenance, errors
