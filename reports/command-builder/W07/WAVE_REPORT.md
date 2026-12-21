# W07 — Fluent 25.2 research gate

Status **PARTIAL**. Coverage r24 has 65 Solution-scoped Fluent paths, including
one complete zero-argument signature, and leaves 4,718 paths in unknown mode.
Tur 3 directly rechecked the official 25.2 Text Command List and startup guide;
the initial transport failures below are historical.

The required OpenCode HY4 Flash Free probe returned HTTP 429 in W00. The
provider reported a retry delay of 3,953 seconds. No alternate model was used.
The official 2025 R2 index was opened in W00 and separates Meshing and Solution.
Individual command coverage was not established by that initial probe.

## Continuation evidence — 2026-12-19

**PARTIAL**. Fluent 25.2 solution has 34 documented paths. Child 5b1bd1e added 16 initialization paths. The solution guide and selected methods are represented in bb50922 and 0e6e605.

The Go initialization response had unknown signatures. The official Chapter 12 supports path and kind classification. The runtime prompt sequence remains unknown.

## 2026-12-20 — Inline examples

**PARTIAL**. `eac8026` adds editable inline examples for `/file/read-case`,
`/solve/iterate` and `/solve/initialize/hyb-initialization`. These examples
retain partial signatures. Interactive prompt order and defaults remain unknown.
`5a97ea5` maps the documented startup example in order and preserves the shared
file command's unknown global mode. `9405412` separates inline examples from
default-renderable complete signatures in coverage reporting.

OpenCode Go `opencode-go/hy4-flash` research log SHA-256
`629d475f391b87a18d23e26f8d56b38eeee8c1fc898d35ef5ec6ccaa73fec150`.
Luna opened the [Text Command List](https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/flu_tcl/x1-50005.html),
[solution chapter](https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/flu_tcl/x1-1000010.html),
[startup example](https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/flu_ug/flu_ug_startramp.html)
and [ACT examples](https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/act_cust_fluent/ch02s02s02.html).
The examples establish inline use, with no native prompt or default claims.
The [prompt guide](https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/flu_tcl/tgd_user_tui_prompt.html)
describes generic prompt syntax. Version-matched runtime evidence remains unavailable.

## 2026-12-21 — Tur 3 direct Fluent 25.2 source check (W07-C17)

**PARTIAL overall; PASS for the rechecked command and selected source paths.**
The Text Command List index directly separates Part II Meshing Mode from Part
III Solution Mode. Luna opened the selected Solution `file/`, `mesh/` and
`solve/` chapters, the prompt guide and the 25.2 startup guide. Unauthenticated
HTTP returned 200 without redirect or login form for the official Ansys pages.
See the shared `W06/chapter-comparison-selected-20261221.json` comparison and
the Tur 3 source log referenced in the W06 report.

The selected Solution chapters contain 873 unique command paths and all 873
match the local Fluent 25.2 catalog. This is not a full Solution TUI
denominator. The catalog currently has 65 Solution-scoped records, one
complete signature and two partial inline examples.

The startup guide's Section 4.1.5.8 states that a startup text command must be
complete without later console input and gives
`solve/initialize/initialize-flow` without arguments. The existing catalog
already records this as the single complete Fluent Solution signature. This
round revalidated that record and added no new command or parameter claim.

The source describes generic prompt syntax and selected inline examples; it
does not establish native prompt sequences for the remaining Solution paths.
No runtime evidence was produced. Full product denominator, source rights and
the other 4,718 unknown-mode paths remain unresolved.


## 2026-12-21 — Tur 7 Solution/shared devamı (W07-C18)

**PARTIAL genel durum; PASS resmi Solution TUI yol paydası ve mode-scope eşlemesi.**
22 Solution TUI bölümünde 3.750 benzersiz yol; bunların 338'i Meshing ile
ortak. Başlangıç kataloğunda Solution sayfa yollarının 3.684'ü vardı, 66'sı
katalogda yoktu. Bu 66 yol doğrudan resmi 25.2 sayfa başlığına bağlanarak
katalog kaynağına eklendi ve `verification_status: documented` oldu;
`parameter_status: unknown` kaldı. Her iki modda bulunan 338 yol `mode_scope:
all` ve iki ayrı resmi bölüm kaynağıyla kaydedildi.

Final Fluent 25.2 katalog dağılımı: `meshing` 1.033, `solution` 3.412,
`all` 338, resmi TUI ağacı dışında `unknown` 165. Böylece 4.783 benzersiz
resmi yoldan 4.783'ü katalogda bulunuyor; resmi eksik 0, indeks dışı 165.
İmza sayıları değişmedi: bir tam imza, sekiz kısmi kayıt; eklenen 66 yolun
hiçbirinde parametre veya prompt uydurulmadı.

`all` kayıtları mode filtrelerinde iki Fluent modunda görünür; kaynaklı
workflow eşlemesi shared komutları kabul eder. Native Windows W07 hedefli
suite: **PASS, 26 passed** (10 test modülü, xdist bulunmadığı için seri;
`test_gui_smoke.py` içindeki 4 test dahil).

After the 66 official-only Solution paths brought the shipped pack to 4,948
records, the offline migration schema guard was updated from the 4,882-record
pre-change baseline. The combined W06/W07/W17/Fluent regression passed **32
tests** with the refreshed shipped-pack count.
