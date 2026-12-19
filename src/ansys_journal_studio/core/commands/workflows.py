"""Project explicit, source-referenced workflow memberships into ordered views."""

from heapq import heappop, heappush


def ordered_stages(pack: dict) -> list[dict]:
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
                if any(row.get(key) != pack.get(key) for key in (
                    "product_id", "version_id", "mode_scope"
                )):
                    raise ValueError("workflow command outside scope")
                if ident in seen:
                    raise ValueError("duplicate stage membership")
                seen.add(ident)
                members.append(row)
                mapped.add(ident)
            stages.append({**stage, "commands": members})
        views.append({**pack, "stages": stages})
    return views, [row for row in commands if row["command_id"] not in mapped]
