"""Deterministic browser projections over the same command IDs."""

import re

from ansys_journal_studio.core.commands.stage_classifier import classify_command_stage
from ansys_journal_studio.core.commands.workflows import ordered_stages, project_workflows
from .command_summaries import command_summary_text

_CAMEL_BOUNDARY_1 = re.compile(r"([a-z0-9])([A-Z])")
_CAMEL_BOUNDARY_2 = re.compile(r"([A-Z]+)([A-Z][a-z])")
_SEARCH_SEPARATORS = re.compile(r"[_\-/\.:\?]+")

PRODUCTS = {
    "Fluent": "fluent", "MAPDL": "mechanical-apdl", "Mechanical": "mechanical",
    "Workbench": "workbench", "SpaceClaim": "spaceclaim", "DesignModeler": "designmodeler",
    "CFX": "cfx", "CFD-Post": "cfd-post", "ICEM": "icem", "TurboGrid": "turbo-grid",
    "AEDT": "aedt", "AQWA": "aqwa", "Motion": "motion", "System Coupling": "system-coupling",
}


def _tree_groups(row):
    path = str(row.get("command_path", ""))
    segments = [part for part in path.split("/") if part]
    scope = (row.get("product_id", ""), row.get("version_id", ""), row.get("language", ""))
    groups = []
    for index, label in enumerate(segments[:-1]):
        groups.append((("group", "tree", *scope, *segments[:index + 1]), label))
    return groups


def browser_entries(commands, view, packs=()):
    if view == "workflow":
        workflows, unknown = project_workflows(commands, list(packs))
        result = []
        for flow in workflows:
            for stage in flow["stages"]:
                groups = [
                    (("group", "workflow", flow["id"]), flow.get("label", flow["id"])),
                    (("group", "workflow", flow["id"], stage["id"]),
                     stage.get("label", stage["id"])),
                ]
                result.extend((groups, row) for row in stage["commands"])
        classified = [
            (classify_command_stage(row), row)
            for row in unknown
        ]
        classified.sort(key=lambda item: (
            item[0][0], item[0][2],
            str(item[1].get("command_path", "")).casefold(),
            str(item[1].get("command_id", "")),
        ))
        for (flow_id, flow_label, _order, stage_id, stage_label), row in classified:
            groups = [
                (("group", "workflow", flow_id), flow_label),
                (("group", "workflow", flow_id, stage_id), stage_label),
            ]
            result.append((groups, row))
        return result
    if view == "tree":
        return [(_tree_groups(row), row) for row in sorted(
            commands, key=lambda item: (str(item.get("command_path", "")), item["command_id"]))]
    if view == "az":
        return [([], row) for row in sorted(
            commands, key=lambda item: (str(item.get("command_path", "")).casefold(),
                                        item["command_id"]))]
    raise ValueError("unknown browser view")


def _normalize_search_text(text: str) -> str:
    spaced = _SEARCH_SEPARATORS.sub(" ", text)
    spaced = _CAMEL_BOUNDARY_2.sub(r"\1 \2", spaced)
    spaced = _CAMEL_BOUNDARY_1.sub(r"\1 \2", spaced)
    return " ".join(spaced.casefold().split())


def search_text(row):
    legacy = row.get("legacy") or {}
    _flow_id, flow_label, _order, _stage_id, stage_label = classify_command_stage(row)
    values = [
        row.get("command_path", ""),
        row.get("category", legacy.get("category", "")),
        row.get("description", legacy.get("summary", "")),
        row.get("summary", ""),
        command_summary_text(row),
        flow_label,
        stage_label,
    ]
    for parameter in row.get("parameters") or ():
        if isinstance(parameter, dict):
            values.append(parameter.get("name", ""))
            default = parameter.get("default")
            if isinstance(default, dict):
                if default.get("value") is not None:
                    values.append(default["value"])
            elif default is not None:
                values.append(default)
        else:
            values.append(parameter)
    for field in documented_fields(row):
        values.append(field.get("name", ""))
        if field.get("default_text"):
            values.append(field["default_text"])
    raw = " ".join(str(value) for value in values if value is not None and str(value))
    normalized = _normalize_search_text(raw)
    return f"{raw.casefold()} {normalized}".strip()


def matches_search(query: str, indexed_text: str) -> bool:
    """Return True when query matches indexed_text directly or via normalized tokens."""
    folded = query.casefold().strip()
    if not folded:
        return True
    if folded in indexed_text:
        return True
    tokens = _normalize_search_text(query).split()
    if not tokens:
        return False
    return all(token in indexed_text for token in tokens)


def is_command_ready(command) -> bool:
    """Return True when a command has a verified full signature or documented editable form."""
    if command.get("parameter_status") == "complete":
        return True
    extensions = command.get("extensions") or {}
    return (extensions.get("tui_inline_form") == "example"
            or bool(extensions.get("documented_subset")))


def documented_fields(row):
    """Return source-described fields whose complete signatures remain unknown."""
    forms = row.get("extensions", {}).get("documented_forms", [])
    if forms:
        return [field for form in forms for field in form["fields"]]
    if row.get("parameter_status") not in ("partial", "unknown"):
        return []
    return row.get("extensions", {}).get("documented_fields", [])


def reference_form_labels(row):
    """Format reference-only argument names and literal notation by variant."""
    labels = []
    for form in row.get("extensions", {}).get("documented_forms", []):
        fields = [field["name"] + (f" [{field['default_text']}]" if "default_text" in field else "")
                  for field in form["fields"]]
        if form["unparsed"]:
            fields.append("…")
        if fields:
            labels.append(" ".join(fields))
    return labels


def reference_workflows(packs, product=None, release=None, mode=None):
    """Return scoped guide references whose command mappings remain unverified."""
    return [
        {**pack, "stages": ordered_stages(pack)}
        for pack in packs
        if pack.get("reference_only") and (not product or pack["product_id"] == product)
        and (not release or pack["version_id"] == release)
        and mode_matches(pack["mode_scope"], mode)
    ]


def mode_matches(scope, selected):
    """Treat an explicitly shared command scope as valid in either Fluent mode."""
    return (not selected or scope == selected
            or (scope == "all" and selected in ("meshing", "solution")))


def workflow_group_labels(packs):
    """Return translation keys for mapped workflow groups."""
    labels = {}
    for pack in packs:
        if pack.get("reference_only"):
            continue
        key = ("group", "workflow", pack["id"])
        if pack.get("label_key"):
            labels[key] = pack["label_key"]
        for stage in pack["stages"]:
            if stage.get("label_key"):
                labels[(*key, stage["id"])] = stage["label_key"]
    return labels
