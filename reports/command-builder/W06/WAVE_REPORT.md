# W06 — Fluent 25.2 research gate

Status **BLOCKED**. The shipped registry has 4,882 Fluent paths and all mode
scopes are unknown. No Meshing/Solution assignment, complete prompt signature
or default can be established from path presence.

The required OpenCode HY4 Flash Free probe returned HTTP 429 in W00. The
provider reported a retry delay of 3,953 seconds. No alternate model was used.
The official 2025 R2 index was opened in W00 and separates Meshing and Solution;
individual command coverage remains unverified. No records were promoted.

## 2026-12-19 retry and packet preparation

The isolated OpenCode 2.4.1 probe with `opencode/hy4-flash-free` was retried
after the reported 3,953-second delay. It again returned HTTP 429
`provider.free-limit` with a 3,863-second delay. No web result was produced.
The deterministic [packet index](research-packet-index.json) covers 5,044
records in 159 packets across Fluent and MAPDL. It is planning evidence only.
Generate a packet using `python scripts/plan_command_research.py --packet
<packet-id> --out <scratch-file>`. Source verification remains BLOCKED.
