import hashlib

import pytest

from scripts.plan_command_research import encode, research_packets


def record(index, product="fixture"):
    return {
        "command_id": f"id-{index:03}", "command_path": f"/example/{index}",
        "product_id": product, "version_id": "1", "mode_scope": "unknown",
        "language": "tui", "parameter_status": "unknown", "verification_status": "unknown",
    }


def test_packets_are_scoped_deterministic_and_complete():
    rows = [record(i) for i in range(65)] + [record(99, "other")]
    packets = research_packets(rows)
    assert packets == research_packets(list(reversed(rows)))
    assert sorted(len(p["commands"]) for p in packets.values()) == [1, 1, 32, 32]
    ids = [row["command_id"] for p in packets.values() for row in p["commands"]]
    assert len(ids) == len(set(ids)) == len(rows)
    assert all(hashlib.sha256(encode(p)).digest() for p in packets.values())
    assert set(next(iter(packets.values()))["commands"][0]) == {"command_id", "command_path"}


def test_packet_validation_and_completed_records():
    row = record(1)
    with pytest.raises(ValueError, match="duplicate"):
        research_packets([row, row])
    with pytest.raises(ValueError, match="size"):
        research_packets([row], size=1)
    row.update(parameter_status="complete", verification_status="documented")
    assert research_packets([row]) == {}
