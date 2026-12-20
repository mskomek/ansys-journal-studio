"""Input conversion and prompt visibility for the command editor."""

import json

from ansys_journal_studio.core.commands.prompts import has_evidence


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
