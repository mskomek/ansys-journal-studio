"""Apply narrowly reviewed facts to migrated records while preserving legacy data."""

from copy import deepcopy


def apply_reviewed(registry: dict, review: dict) -> dict:
    if review.get("schema_version") != 1:
        raise ValueError("unsupported reviewed overlay")
    rows = {row["command_id"]: row for row in registry["commands"]}
    sources = {source["source_id"]: source for source in review["sources"]}
    if len(sources) != len(review["sources"]):
        raise ValueError("duplicate reviewed source")
    updated = {}
    for fact in review["records"]:
        ident = fact["command_id"]
        if ident in updated or ident not in rows:
            raise ValueError("duplicate or unknown reviewed command")
        original = rows[ident]
        if (original["command_path"] != fact["command_path"]
                or original["mode_scope"] != "unknown"
                or original["verification_status"] != "unknown"):
            raise ValueError("reviewed command does not match the migration")
        source = sources.get(fact["source_id"])
        if not source or source.get("release") != original["version_id"]:
            raise ValueError("reviewed source release mismatch")
        allowed_modes = {"meshing", "solution"}
        if original.get("product_id") == "mechanical-apdl":
            allowed_modes.add("unknown")
        if fact["kind"] not in ("executable", "menu") or fact["mode_scope"] not in allowed_modes:
            raise ValueError("invalid reviewed classification")
        row = deepcopy(original)
        row.update(kind=fact["kind"], mode_scope=fact["mode_scope"],
                   verification_status="documented", sources=[deepcopy(source)])
        fields = ["command_path", "kind"]
        if fact["mode_scope"] != "unknown":
            fields.append("mode_scope")
        if fact.get("extensions"):
            row["extensions"] = deepcopy(fact["extensions"])
            fields.extend(f"extensions.{key}" for key in fact["extensions"])
        row["field_evidence"] = [
            {"field": field, "source_id": fact["source_id"], "level": "documented",
             "locator": fact["locator"]} for field in fields
        ]
        if "parameters" in fact:
            status = fact.get("parameter_status")
            if status == "complete" and fact["parameters"] == []:
                if fact.get("prompts") != [] or not fact.get("signature_locator"):
                    raise ValueError("empty signature requires explicit evidence")
                row["parameter_status"] = "complete"
                row["field_evidence"].extend(
                    {"field": field, "source_id": fact["source_id"], "level": "documented",
                     "locator": fact["signature_locator"]}
                    for field in ("parameter_status", "prompts")
                )
                updated[ident] = row
                continue
            if status == "complete":
                evidence = fact.get("parameter_evidence", [])
                if (not fact.get("signature_locator") or not fact.get("prompts")
                        or not evidence or any(item.get("source_id") != fact["source_id"]
                                               for item in evidence)):
                    raise ValueError("complete signature requires source-linked evidence")
                row["parameters"] = deepcopy(fact["parameters"])
                row["prompts"] = deepcopy(fact["prompts"])
                row["prompt_start"] = fact["prompt_start"]
                row["parameter_status"] = "complete"
                row["field_evidence"].extend(
                    {"field": field, "source_id": fact["source_id"], "level": "documented",
                     "locator": fact["signature_locator"]}
                    for field in ("parameter_status", "prompts")
                )
                row["field_evidence"].extend(
                    {**deepcopy(item), "level": "documented"} for item in evidence
                )
                updated[ident] = row
                continue
            if status != "partial" or not fact.get("parameter_evidence"):
                raise ValueError("reviewed parameters require partial status and evidence")
            evidence = fact["parameter_evidence"]
            source_ids = {item.get("source_id") for item in evidence}
            if any(ident not in sources or sources[ident].get("release") != original["version_id"]
                   for ident in source_ids):
                raise ValueError("reviewed parameter source release mismatch")
            row["sources"].extend(deepcopy(sources[ident]) for ident in sorted(source_ids - {fact["source_id"]}))
            row["parameters"] = deepcopy(fact["parameters"])
            row["parameter_status"] = "partial"
            row["field_evidence"].extend(
                {**deepcopy(item), "level": "documented"} for item in evidence
            )
        updated[ident] = row
    result = {**registry, "commands": [updated.get(row["command_id"], row)
                                       for row in registry["commands"]]}
    if review.get("workflow_packs"):
        result["workflow_packs"] = [
            *registry.get("workflow_packs", []), *deepcopy(review["workflow_packs"])
        ]
    return result
