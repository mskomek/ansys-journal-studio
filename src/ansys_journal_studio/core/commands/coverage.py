"""Count coverage against explicit denominators without inferring completeness."""

from collections import Counter, defaultdict

from .prompts import has_evidence
from .render import render_command
from .validation import validate_registry

SCOPE = ("product_id", "version_id", "mode_scope", "language")


def coverage_report(commands: list[dict], official_paths=None) -> dict:
    errors = validate_registry({"schema_version": 2, "commands": commands})
    if errors:
        raise ValueError("invalid registry: " + "; ".join(errors[:5]))
    groups = defaultdict(list)
    for row in commands:
        groups[tuple(row[key] for key in SCOPE)].append(row)
    summaries, unresolved = [], []
    for scope, rows in sorted(groups.items()):
        kinds = Counter(row["kind"] for row in rows)
        params = [p for row in rows for p in row["parameters"]]
        verified_defaults = sum(
            p["default"]["kind"] == "literal" and has_evidence(
                row, f"parameters.{p['name']}.default"
            ) for row in rows for p in row["parameters"]
        )
        paths = {row["command_path"] for row in rows if row["kind"] != "alias"}
        universe = None if official_paths is None or scope not in official_paths else set(
            official_paths[scope]
        )
        ready = sum(row["parameter_status"] == "complete" and render_command(row).ready for row in rows)
        inline_examples = sum(
            row["parameter_status"] == "partial"
            and row.get("extensions", {}).get("tui_inline_form") == "example"
            and has_evidence(row, "extensions.tui_inline_form") for row in rows
        )
        action_subsets = sum(
            row["parameter_status"] == "partial"
            and row.get("extensions", {}).get("documented_subset") is True
            and has_evidence(row, "extensions.documented_subset") for row in rows
        )
        summaries.append({
            "scope": dict(zip(SCOPE, scope, strict=True)), "records": len(rows),
            "unique_non_alias_paths": len(paths), "kinds": dict(sorted(kinds.items())),
            "complete_signatures": sum(row["parameter_status"] == "complete" for row in rows),
            "parameters": len(params), "documented_literal_defaults": verified_defaults,
            "documented_records": sum(row["verification_status"] == "documented" for row in rows),
            "runtime_records": sum(row["verification_status"] == "runtime" for row in rows),
            "default_renderable": ready,
            "documented_inline_examples": inline_examples,
            "documented_action_subsets": action_subsets,
            "official_denominator": len(universe) if universe is not None else None,
            "missing_official_paths": len(universe - paths) if universe is not None else None,
            "outside_official_paths": len(paths - universe) if universe is not None else None,
        })
        for row in rows:
            if row["kind"] == "menu" and row["verification_status"] in ("documented", "runtime"):
                continue
            if row["parameter_status"] != "complete" or row["verification_status"] == "unknown":
                unresolved.append({"command_id": row["command_id"], "scope": list(scope),
                                   "reason": "signature or verification unknown"})
    return {"schema_version": 1, "scopes": summaries,
            "unresolved": sorted(unresolved, key=lambda item: item["command_id"])}
