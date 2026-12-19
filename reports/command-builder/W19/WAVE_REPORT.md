# W19 — Local runtime verification

Status **BLOCKED** for actual ANSYS execution. The local Fluent executable
reports version 25.2.0. A valid local license and permission to consume it
could not be independently established. No ANSYS process was launched.

| Product / scope | Static / GUI | Runtime |
| --- | --- | --- |
| Fluent 25.2 | PASS for unverified draft insertion and undo | NOT_RUN |
| MAPDL 25.2 catalog | PASS for unverified draft insertion and undo | NOT_RUN |
| Other products and releases | NOT_RUN | NOT_RUN |

The new native wx test uses shipped records and a simulated dialog decision
for both insertion actions. It verifies that unverified records cannot insert
executable syntax. Synthetic verified-record tests remain separate. No
recorder transcript, geometry, solver result or license evidence is claimed.

## Continuation evidence — 2026-12-19

**BLOCKED for runtime**. The local Fluent executable version was previously identified as 25.2.0. Local license availability and authorization remain unverified. All real ANSYS runtime scenarios are NOT_RUN.

Native GUI and static rendering tests do not establish solver behavior. No cluster, SSH or license changes were made.
