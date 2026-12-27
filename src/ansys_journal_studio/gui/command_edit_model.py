"""Input conversion, formatting helpers, and prompt visibility for the command editor."""

import json

from ansys_journal_studio.core.commands.prompts import has_evidence

_HINT_FALLBACKS = {
    "integer": ("edit.hint.integer", "e.g. 10"),
    "decimal": ("edit.hint.decimal", "e.g. 0.5"),
    "list": ("edit.hint.vector", "[0, 0, 1]"),
    "vector": ("edit.hint.vector", "[0, 0, 1]"),
    "path": ("edit.hint.path", "path/to/file"),
    "string": ("edit.hint.text", "Enter value"),
    "token": ("edit.hint.text", "Enter value"),
    "reference": ("edit.hint.text", "Enter value"),
}


def parse_input(parameter, raw):
    kind = parameter["type"]
    if kind == "integer":
        return int(raw)
    if kind == "decimal":
        return float(raw)
    if kind in ("list", "vector"):
        value = json.loads(raw)
        if not isinstance(value, list):
            raise ValueError("expected a JSON list")
        return value
    return raw


def has_evidenced_literal_default(parameter, command=None):
    default = parameter.get("default") or {}
    if default.get("kind") != "literal" or "value" not in default:
        return False
    if command is None:
        return True
    return has_evidence(command, f"parameters.{parameter['name']}.default")


def is_parameter_required(parameter, command=None):
    default = parameter.get("default") or {}
    if has_evidenced_literal_default(parameter, command):
        return False
    return bool(parameter.get("required")) or default.get("kind") == "required"


def format_default_value(value):
    if isinstance(value, list):
        return json.dumps(value, ensure_ascii=False)
    return str(value)


def format_parameter_hint(parameter, i18n_text, command=None):
    evidenced_literal = has_evidenced_literal_default(parameter, command)
    required = is_parameter_required(parameter, command)
    requirement = i18n_text("edit.required") if required else i18n_text("edit.optional")
    kind = str(parameter.get("type", ""))
    type_key = f"edit.type.{kind}"
    translated_type = i18n_text(type_key)
    type_label = kind if translated_type == type_key else translated_type
    parts = [requirement, type_label]
    units = str(parameter.get("units") or "").strip()
    if units:
        parts.append(units)
    if evidenced_literal:
        formatted = format_default_value(parameter["default"]["value"])
        template = i18n_text("edit.default_value")
        parts.append(
            template.format(value=formatted) if "{value}" in template else f"{template}: {formatted}"
        )
    description = str(parameter.get("description") or "").strip()
    if description:
        parts.append(description)
    return " · ".join(part for part in parts if part)


def parameter_placeholder(parameter, i18n_text, command=None):
    if has_evidenced_literal_default(parameter, command):
        formatted = format_default_value(parameter["default"]["value"])
        if formatted:
            return formatted
    hint_spec = _HINT_FALLBACKS.get(parameter.get("type"))
    if not hint_spec:
        return ""
    key, fallback = hint_spec
    translated = i18n_text(key)
    return fallback if translated == key else translated


def command_summary(command):
    extensions = command.get("extensions") or {}
    legacy = command.get("legacy") or {}
    for candidate in (
        command.get("summary"),
        command.get("description"),
        extensions.get("summary"),
        legacy.get("summary"),
    ):
        if isinstance(candidate, str) and candidate.strip():
            return candidate.strip()
    return ""


def format_status_summary(result, errors, i18n_text):
    all_errors = [f"{name}: {error}" for name, error in errors.items()] + list(result.errors)
    if result.ready and not errors:
        if result.warnings:
            template = i18n_text("edit.status_ready_warnings")
            return (
                template.format(count=len(result.warnings))
                if "{count}" in template
                else template
            )
        return i18n_text("edit.status_ready")
    count = max(len(all_errors), 1)
    template = i18n_text("edit.status_errors")
    prefix = template.format(count=count) if "{count}" in template else template
    return f"{prefix}: {all_errors[0]}" if all_errors else prefix


def active_names(command, supplied):
    if command.get("extensions", {}).get("tui_inline_form") == "example":
        return [parameter["name"] for parameter in command.get("parameters", [])]
    nodes = {node["id"]: node for node in command.get("prompts", [])}
    parameters = {p["name"]: p for p in command.get("parameters", [])}
    names = []
    cursor = command.get("prompt_start")
    seen = set()
    while cursor in nodes and cursor not in seen:
        seen.add(cursor)
        node = nodes[cursor]
        name = node["parameter"]
        names.append(name)
        branches = node.get("branches", {})
        if branches:
            default = parameters[name]["default"]
            if name in supplied:
                value = supplied[name]
            elif default["kind"] == "literal" and has_evidence(
                command, f"parameters.{name}.default"
            ):
                value = default["value"]
            else:
                break
            cursor = branches.get(json.dumps(value, ensure_ascii=False, separators=(",", ":")),
                                  node.get("next"))
        else:
            cursor = node.get("next")
    return names


def draft_comment(command):
    language = command.get("language")
    prefix = {"tui": ";", "scheme": ";", "apdl": "!", "python": "#",
              "system-coupling": "#", "cfd-post": "#", "ccl": "#"}.get(language)
    path = command.get("command_path", "")
    if not prefix or not path or any(ord(char) < 32 for char in path):
        return None
    return f"{prefix} Unverified command: {path}\n"
