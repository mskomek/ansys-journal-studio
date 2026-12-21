"""Project explicit, source-referenced workflow memberships into ordered views."""

from heapq import heappop, heappush
from urllib.parse import urlsplit


def _validate_shape(pack: dict) -> None:
    if not isinstance(pack, dict) or not isinstance(pack.get("id"), str) or not pack["id"]:
        raise ValueError("workflow requires an ID")
    for key in ("product_id", "version_id", "mode_scope"):
        if not isinstance(pack.get(key), str) or not pack[key]:
            raise ValueError("workflow requires a scope")
    for key in ("stages", "sources", "edges"):
        if not isinstance(pack.get(key, []), list):
            raise ValueError(f"workflow {key} must be a list")
    if "stages" not in pack:
        raise ValueError("workflow requires stages")
    source_ids = set()
    for source in pack.get("sources", []):
        if not isinstance(source, dict) or not isinstance(source.get("source_id"), str):
            raise ValueError("invalid workflow source")
        try:
            url = urlsplit(str(source.get("url", "")))
        except ValueError as exc:
            raise ValueError("invalid workflow source URL") from exc
        if (not source["source_id"] or source["source_id"] in source_ids
                or url.scheme != "https" or not url.netloc
                or source.get("release") != pack["version_id"]
                or source.get("level") not in ("documented", "runtime")
                or not source.get("locator") or not source.get("accessed_utc")):
            raise ValueError("workflow source requires release-matched evidence")
        source_ids.add(source["source_id"])
    for stage in pack["stages"]:
        if not isinstance(stage, dict) or not isinstance(stage.get("id"), str) or not stage["id"]:
            raise ValueError("invalid workflow stage")
        if pack.get("reference_only") and (
            not isinstance(stage.get("source_id"), str)
            or stage["source_id"] not in source_ids or stage.get("commands")
        ):
            raise ValueError("guide reference requires a source and no command mappings")
        for key in ("commands", "prerequisites"):
            if not isinstance(stage.get(key, []), list):
                raise ValueError(f"stage {key} must be a list")
        if any(not isinstance(ident, str) for ident in stage.get("commands", [])):
            raise ValueError("invalid workflow command ID")
        shared = stage.get("shared_commands", [])
        if (not isinstance(shared, list) or any(not isinstance(ident, str) for ident in shared)
                or len(set(shared)) != len(shared) or not set(shared) <= set(stage.get("commands", []))
                or (shared and stage.get("source_id") not in source_ids)):
            raise ValueError("shared commands require stage membership and source evidence")
        command_sources = stage.get("command_sources", {})
        if (not isinstance(command_sources, dict)
                or any(not isinstance(ident, str) or not isinstance(source, str)
                       for ident, source in command_sources.items())
                or not set(command_sources) <= set(stage.get("commands", []))
                or not set(command_sources.values()) <= source_ids):
            raise ValueError("command source requires stage membership and source evidence")
        for prerequisite in stage.get("prerequisites", []):
            if (not isinstance(prerequisite, dict)
                    or not isinstance(prerequisite.get("alternatives"), list)
                    or any(not isinstance(ident, str) for ident in prerequisite["alternatives"])
                    or not isinstance(prerequisite.get("source_id"), str)):
                raise ValueError("invalid workflow prerequisite")
    for link in pack.get("edges", []):
        if not isinstance(link, dict) or any(
            not isinstance(link.get(key), str) for key in ("before", "after", "source_id")
        ):
            raise ValueError("invalid workflow edge")


def ordered_stages(pack: dict) -> list[dict]:
    _validate_shape(pack)
    stages = pack["stages"]
    by_id = {stage["id"]: stage for stage in stages}
    if len(by_id) != len(stages):
        raise ValueError("duplicate workflow stage")
    sources = {source["source_id"] for source in pack.get("sources", [])}
    incoming = {ident: 0 for ident in by_id}
    outgoing = {ident: set() for ident in by_id}

    def edge(before, after, source):
        if source not in sources:
            raise ValueError("workflow ordering requires a source")
        if before not in by_id or after not in by_id:
            raise ValueError("unknown workflow stage")
        if after not in outgoing[before]:
            outgoing[before].add(after)
            incoming[after] += 1

    for link in pack.get("edges", []):
        edge(link["before"], link["after"], link["source_id"])
    for stage in stages:
        if stage.get("commands") and stage.get("source_id") not in sources:
            raise ValueError("workflow membership requires a source")
        for prerequisite in stage.get("prerequisites", []):
            alternatives = prerequisite["alternatives"]
            if not alternatives:
                raise ValueError("empty prerequisite alternatives")
            for before in alternatives:
                edge(before, stage["id"], prerequisite["source_id"])

    index = {stage["id"]: pos for pos, stage in enumerate(stages)}
    ready = []
    for ident, count in incoming.items():
        if count == 0:
            heappush(ready, (index[ident], ident))
    result = []
    while ready:
        _, ident = heappop(ready)
        result.append(by_id[ident])
        for target in sorted(outgoing[ident]):
            incoming[target] -= 1
            if incoming[target] == 0:
                heappush(ready, (index[target], target))
    if len(result) != len(stages):
        raise ValueError("cyclic workflow stages")
    return result


def project_workflows(commands: list[dict], packs: list[dict]) -> tuple[list[dict], list[dict]]:
    by_id = {row["command_id"]: row for row in commands}
    if len(by_id) != len(commands):
        raise ValueError("duplicate command ID")
    mapped, views, workflow_ids = set(), [], set()
    for pack in packs:
        _validate_shape(pack)
        if pack["id"] in workflow_ids:
            raise ValueError("duplicate workflow ID")
        workflow_ids.add(pack["id"])
        stages = []
        for stage in ordered_stages(pack):
            members, seen = [], set()
            for ident in stage.get("commands", []):
                if ident not in by_id:
                    raise ValueError("unknown workflow command")
                row = by_id[ident]
                same_product = all(row.get(key) == pack.get(key) for key in ("product_id", "version_id"))
                shared = row.get("mode_scope") in ("unknown", "all") and ident in stage.get("shared_commands", [])
                if ident in stage.get("shared_commands", []) and not shared:
                    raise ValueError("shared workflow command requires unknown mode scope")
                if not same_product or (row.get("mode_scope") != pack.get("mode_scope") and not shared):
                    raise ValueError("workflow command outside scope")
                if ident in seen:
                    raise ValueError("duplicate stage membership")
                seen.add(ident)
                members.append(row)
                mapped.add(ident)
            stages.append({**stage, "commands": members})
        views.append({**pack, "stages": stages})
    return views, [row for row in commands if row["command_id"] not in mapped]
