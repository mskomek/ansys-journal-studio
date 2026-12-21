# W20 — Luna final audit and delivery

Status **PARTIAL**. Tur 6 started at
`6118c6ff26c8a1743177df497453700e521517ce` on
`codex/ansys-command-builder-waves` with a clean worktree. Final independent
audit: `AUDIT-20261221-r21.md`.

## Acceptance matrix

| Request | Result | Evidence |
| --- | --- | --- |
| W04 shipped offline render | PASS | 81 source-backed complete signatures; 46 default-renderable goldens; unresolved records fail closed. |
| W05 shipped native insertion | PASS | All 46 default-renderable records tested with both buttons; validation, preview, one Undo and draft fallback covered. |
| W16 i18n and automatic keyboard/focus | PARTIAL | EN/TR parity and native wx focus checks pass; manual DPI and screen-reader checks remain open. |
| W18 packaging contract | PASS | Offline wheel, isolated install and API 2 plugin contract verified for the implemented subset. |
| W19 real ANSYS execution | BLOCKED | No licensed runtime was verified; actual ANSYS execution is `NOT_RUN`. |

The shipped packs load 7,128 command records and 32 workflow definitions. They
contain 81 complete signatures and 46 commands that render from documented
defaults. Coverage still reports 7,027 unresolved records; 62 documented
partial examples remain separate from complete signatures. Product inventories,
release denominators, signature coverage and source redistribution rights are
not complete. W00 and W06–W17 remain PARTIAL; W01–W05 and the implemented W18
packaging contract are PASS; W19 is BLOCKED.

The final native Windows suite passed 324 tests. Ruff passed, and all 192
tracked first-party Python files are at or below 450 lines (maximum 448). The
Python 3.12.4 offline wheel has SHA-256
`1534f8f4c2b881de60ba071c1badf652629b897b6d7c2a1f37baecd2e0bf4536`.
All 128 package files match between source, wheel and isolated install. The
installed package loads 7,128 commands and 32 workflows. API 2 plugin
`org.hpcclient.ansyslint` exports 38 files with matching hashes.

Validation logs and packaging evidence are under
`D:\Projeler\.tmp\ansys-journal-studio\command-builder\20261221\round6\`;
`SHA256SUMS.txt` contains their SHA-256 digests. No push, PR, merge, release,
tag, cluster, SSH, license action or ANSYS run was performed.
