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

## Local continuation

Children `413c504`, `46ebedf`, and `0b0b2f1` add structural response
checks, public prompt generation and a hash-bound manual field-review ledger.
They perform no network access or production promotion.

Child `960f9d0` compares the catalog with the locally installed 25.2 Fluent
GUI help XML. The source is
`commonfiles/help/en-us/fluent_gui_help/fluent_gui_help.xml` under the
installation root. Its SHA-256 is
`f74efb16db836651ee747fafed896535e96445a61e8de396fffef69de4821bea`.
The file contains 118,819 GUI help sections. A path-to-ID spelling heuristic
finds 196 unique leads and 4,686 unmatched catalog records. These are
GUI help leads only. TUI signatures, defaults, mode and workflow order remain
unverified. No help prose was copied into the repository.

## Final permitted retry

OpenCode 2.4.1 with `opencode/hy4-flash-free` was retried after the second
reported cooldown. Packet `research-2bb30ec1bc13-0016` contains 32 public
Fluent paths. It was selected as a mesh-related research lead. Its mode
remains unknown. The provider returned HTTP 429 `provider.free-limit` before
any research output, with a new 4,294-second delay. No alternate model was used.
The response log SHA-256 is
`4ed5d8cc3c03c1fbed383d5a6ad2745c0322909616b912c72652a66025e9691d`
No further retries were made.

## User-requested retry

The additional user-requested OpenCode retry used
`opencode/hy4-flash-free` and packet `research-2bb30ec1bc13-0016`.
It returned HTTP 429 `provider.free-limit` before producing research output.
The provider reported a 3,909-second retry delay. No alternative model was used.
Response log SHA-256
`2f319a00c560b8807865b1ac7a7c61e865236555cd726ab2c0717ffd40288127`.

## Continuation evidence — 2026-12-19

**PARTIAL**. Fluent 25.2 meshing has 95 documented paths and no complete signatures. The selected file, mesh and solve chapter comparison covers 1,305 unique headings. See chapter-comparison-solve.json and the current packet index.

Path and mode evidence does not establish prompt order. No full Fluent denominator is claimed. OpenCode Go replaced the rate-limited Free transport with explicit user authorization.

## 2026-12-20 — Rapid-octree and journal version

**PARTIAL**. `05025a8` records three meshing settings from the 25.2 migration
manual. Volume specification may open a context menu. Boundary optimization
requires Projection. The recorded values are documented examples, and prompt
order and defaults remain unknown. The shared `/file/set-tui-version` example
accepts only the selected release, 25.2, and remains a partial signature.

OpenCode Go `opencode-go/hy4-flash` research SHA-256
`807a53341cca0bb89ce1b8427726bfe97540c6e0329e9fcd214579f73aceabc4`.
Luna opened the [migration chapter](https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/flu_mig/flu_mig_chp_tui.html),
[meshing command list](https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/flu_tcl/tgd_tcl_tui_mesh.html)
and [journal guide](https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/flu_ug/tgd_user_file.html).
`59e222d` refreshes the packet index. Native prompts and runtime verification
remain open. No full meshing denominator is claimed.

## 2026-12-20 — CFD-Post action reference

**PARTIAL**. OpenCode Go `opencode-go/hy4-flash` completed 32 web fetches and
6 searches. Its event log SHA-256 is
`2f3d506abebfc33e5036864e6c70072244b5030b47f6232e2b6d51647bedc3d6`.
Luna opened the 25.2 [hardcopy](https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/cfd_post/i1319515.html),
[chart](https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/cfd_post/CJAJJBJC.html),
[import](https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/cfd_post/i1319592.html),
[export](https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/cfd_post/i1319596.html),
[calculate](https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/cfd_post/i1308227.html)
and [delete](https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/cfd_post/CJAEDGGB.html)
pages. Print and chart syntax is documented. Export and calculate depend on
singletons whose complete inline fields were not established. Import and delete
remain partial. `research-packet-index-v23.json` contains 200 open packets.
No runtime verification or official full-product denominator is claimed.

## 2026-12-20 — ICEM programmer reference

**PARTIAL**. OpenCode Go `opencode-go/hy4-flash` completed 16 web fetches and
6 searches. Event log SHA-256
`1c521fea70dce94543687d1f212c624bc97fda95cd44bbf5bfb69cc8aec8884f`.
Luna opened the seven selected 25.2 Programmer's Guide pages listed in
`src/ansys_journal_studio/data/packs/icem/25.2/inventory.json` and the
[notation convention](https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/icm_pguide/ipguide_convention.html).
The index matches 799 unique command-shaped paragraph headings. It records
1,904 marked argument names and 558 bracketed default strings across 804 forms.
213 forms contain unparsed notation. Source hashes and the extraction script
are retained. These counts cover the selected heading format and pages only.
Aliases, obsolete commands, type semantics and other pages require review.
`research-packet-index-v24.json` contains 225 open packets.

## 2026-12-20 — TurboGrid action reference

**PARTIAL**. OpenCode Go `opencode-go/hy4-flash` completed 60 web fetches and
14 searches, with five fetch errors. Event log SHA-256
`f661df6836944119e975de4e14458ad013bff03c4fc37f849ce8f1d0d9c61fec`.
Luna opened the 25.2 [action reference](https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/tg_ref/i1000287.html),
[mesh](https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/tg_ref/tg_creating_mesh.html),
[mesh export](https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/tg_ref/i1013493.html),
[batch example](https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/tg_ref/tg_ex_mesh_diff_curve_files.html)
and the individual state, session, print, chart and delete pages.
The batch example includes `onefile`, absent from the formal `savemesh`
signature. Its default and full semantics remain unknown. The documented
action subset stays partial. The reference guide does not provide a complete
CCL object/parameter inventory. Index v25 has 226 open research packets.
