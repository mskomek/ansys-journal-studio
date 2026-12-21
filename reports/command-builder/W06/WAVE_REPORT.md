# W06 — Fluent 25.2 research gate

Status **PARTIAL**. The shipped registry has 4,882 Fluent paths. Coverage r24
classifies 99 as Meshing, 65 as Solution and leaves 4,718 with unknown mode.
The W00 transport failures below are historical; Tur 3 confirms direct access
to selected Fluent 25.2 pages.

The required OpenCode HY4 Flash Free probe returned HTTP 429 in W00. The
provider reported a retry delay of 3,953 seconds. No alternate model was used.
The official 2025 R2 index was opened in W00 and separates Meshing and Solution.
Individual command coverage was not established in that initial probe. No
records were promoted in that probe.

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

## 2026-12-21 — Tur 3 direct Fluent 25.2 source check (W06-C31)

**PARTIAL**. OpenCode Go `opencode-go/hy4-flash` completed the requested
research-only check. Its event log is retained at
`D:\Projeler\.tmp\ansys-journal-studio\command-builder\20261221\round3\hy4-fluent-25-2-research.log`
with SHA-256 `C7703251A6FD916CFAFA1032633A217DC16F1880C25625E26E843BF8FB3F218E`.
`opencode models` listed this exact model ID.

Luna independently opened the official 25.2 Fluent Text Command List, selected
Meshing and Solution chapters, the prompt guide and User's Guide sections.
Unauthenticated HTTP checks returned 200 with no redirects or login form for
those Ansys pages. The per-URL status and body-hash log is in the requested
temporary folder; its SHA-256 is
`A683BDA07DCBBF101DD2F13E4DF6F21D6D4B4DE85AD6D3B0DDD136BFDBBED0D4`.

The repository comparison script refreshed
[`chapter-comparison-selected-20261221.json`](chapter-comparison-selected-20261221.json).
It parses selected official command headings and matches them against the
local Fluent 25.2 catalog:

| Selected official pages | Headings | Local path matches | Missing |
| --- | ---: | ---: | ---: |
| Meshing `file/` and `mesh/` | 446 | 446 | 0 |

This is a selected-chapter denominator, not a full Meshing TUI denominator.
The local Meshing scope remains 99 paths with no complete signatures.

The `mesh/thin-volume-mesh/create` page shows an example dialog with source
and target face-zone lists, gap thickness `[0]`, number of divisions `[1]`,
growth rate `[1]` and overlap remeshing `[yes]`, in that order before the
thin-gap operation prompts. The page labels this an example dialog, so this
round records partial source evidence and does not promote a full signature
or change the catalog.

The full Fluent denominator remains unknown. Coverage r24 and
`unresolved.jsonl` therefore remain unchanged; selected pages do not establish
a whole-product denominator. Research-packet index v29 remains at 226 packets
because no command-ID batch or catalog record was added. The official PyFluent
`/version/25.2/` URL returned 404; its stable 0.45.0 docs are not used as
Fluent 25.2 TUI evidence.


## 2026-12-21 — Tur 7: tam Fluent 25.2 Meshing TUI envanteri (W06-C32)

**PARTIAL genel durum; PASS tam resmî Meshing TUI paydası ve kaynak eşlemesi.**
`flu_tcl.html` HTTP 200, yönlendirme/login formu olmadan açıldı. İndeksteki
64 Meshing/Solution ve alt bağlantısının tamamı doğrudan açıldı; her yanıtın
HTTP durumu, byte sayısı ve gövde SHA-256'sı
`fluent-tcl-inventory-20261221.json` içindedir. 15 Meshing TUI bölümünde 1.371
benzersiz resmî yol bulundu; başlangıçtaki 4.882 yerel yolun 1.371'i eşleşti,
Meshing paydasında eksik yok. 338 yol iki modda da yayımlandı.

W06, önceki `mode_scope: unknown` olan 934 Meshing-exclusive yerel yolu
resmî bölüm URL'si ve gövde SHA-256'sı ile `documented` yaptı. Mevcut 99
Meshing kaydı ile birlikte Meshing kapsamı 1.033 belgelenmiş yol oldu.
Parametre/promptsuz imza iddiası eklenmedi; bu 934 yolun imza durumu
`unknown` kaldı. W07 devam adımında 3.412 Solution-exclusive ve 338 shared yol da sınıflandırıldı; 64/64 resmi yol başlangıç kataloğunda veya eklenen 66 yol kaydında temsil ediliyor. Tamamlayıcı sonuç `reports/command-builder/W07/AUDIT-20261221-r7.md` içindedir.

Başlangıç kataloğunun iki-mod toplamı 4.783 benzersiz resmî yol; 4.717 yerel
eşleşme, 66 Solution yolu eksik ve 165 yerel yol resmî TUI indeksinin dışındaydı.
Bu sayıların ayrıntısı ve 64 HTTP yanıt kanıtı yukarıdaki envanter JSON'undadır.
Kaynak kullanım hakları `unverified`, gerçek ANSYS `NOT_RUN`.

W06 focused regression: **PASS, 9 passed**. `pytest-xdist` kurulu olmadığı için
bu beş test modülü tek seri çağrıda çalıştırıldı. İlk çağrıda eski 20-menu
beklentisi yeni 112 sayısına göre güncellendi; başarılı tekrarın logu Tur 7
temp klasöründedir.
