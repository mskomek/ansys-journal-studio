# Smart Search and Ergonomics

ANSYS Journal Studio is designed so engineers can find, understand, and insert commands quickly without memorizing thousands of TUI paths or APDL mnemonics.

---

## 1. Zero Unclassified Commands Across 7,211 Records

The shipped catalog contains **7,211 command records** across **14 ANSYS products**:

- **Fluent** (Meshing TUI, Solution TUI, Scheme)
- **Mechanical APDL** (`.mac`)
- **Mechanical** (Python API)
- **Workbench** (`.wbjn`)
- **CFD-Post** (`.cse` / CCL)
- **CFX** (CCL)
- **ICEM CFD** (Tcl)
- **TurboGrid** (CCL)
- **AEDT** (Python API)
- **AQWA** (Input Deck)
- **System Coupling** (Python API)
- **SpaceClaim**, **DesignModeler**, **Motion**

In **Workflow** view, every single command is assigned to a numbered, top-to-bottom engineering stage via a deterministic stage classifier (`stage_classifier.py`). There are **0 Unclassified** commands across all 7,211 entries.

- **Fluent Meshing**: 7 numbered stages (`1. Session & File I/O` → `7. Display & Switch to Solution`)
- **Fluent Solution**: 7 numbered stages (`1. Case, Data & Session` → `7. Post-Processing, Reports & Export`)
- **Mechanical APDL**: 7 numbered stages (`1. Session & Preprocessor Control` → `7. APDL Scripting, Graphics & Utilities`)
- **ICEM CFD**: 6 numbered stages (`1. Session & Project I/O` → `6. Output, Display & Utilities`)
- **Mechanical**: 5 numbered stages (`1. Model & Analysis Setup` → `5. Post-Processing & Results`)
- **Workbench / CFD-Post / AEDT / TurboGrid / System Coupling**: 3 numbered stages each

You can also switch between **Workflow**, **Command Tree** (hierarchical path segments), and **A–Z** (flat alphabetical) views at any time, and toggle **Ready only** to focus strictly on commands with verified complete signatures or documented editable forms.

---

## 2. Multi-Version Baseline Support (`24.2` – `26.1`)

ANSYS Journal Studio supports selecting **24.2**, **25.1**, **25.2**, or **26.1** in the release selector:

- **25.2** is the primary shipped baseline catalog.
- When you select **24.2**, **25.1**, or **26.1**, the Command Browser never goes empty: it automatically falls back to the **25.2** baseline catalog and displays a transparent indicator in the status count:
  ```text
  Baseline catalog: 25.2 (requested 26.1)
  ```
- Meanwhile, the offline linter applies **release-specific version-boundary rules** across `24.2`–`26.1` so deprecated or version-sensitive syntax is still flagged accurately for your selected release.

---

## 3. Description-Aware, Separator- & camelCase-Tolerant Smart Search

The search index (`browser_views.py`) indexes more than just the raw command path. For every command, it combines:

- Command path (e.g., `/define/models/viscous/kw-sst?`, `GetSystem`, `ET`)
- Category, catalog description, and curated plain-language engineering summary
- Workflow and stage labels (e.g., `Fluent Meshing Workflow`, `6. Volume Mesh & Quality`)
- Parameter names, default values, and documented fields

Before matching, both the index and your query are normalized across:
- **Separators**: `_`, `-`, `/`, `.`, `:`, and `?` are treated as token boundaries.
- **camelCase / PascalCase boundaries**: `GetSystem` → `get system`, `FileName` → `file name`, `WriteMesh` → `write mesh`.
- **Multi-token AND matching**: All tokens in your query must appear somewhere in the command's indexed fields (in any order).

### Example Queries That Just Work

| Query You Type | Why It Matches | Top Command Found |
| --- | --- | --- |
| `write_mesh` | Underscore matches hyphen in path | `/file/write-mesh` |
| `WriteMesh` | camelCase splits into `write` + `mesh` | `/file/write-mesh` |
| `sst turbulence` | Matches curated engineering summary | `/define/models/viscous/kw-sst?` |
| `save case` | Matches curated summary for case export | `/file/write-case`, `/file/write-case-data` |
| `hybrid initialization` | Matches summary & path tokens | `/solve/initialize/hyb-initialization` |
| `convergence iterate` | Matches summary & command path | `/solve/iterate` |
| `element type` | Matches MAPDL summary/description | `ET` |
| `get_system` | Underscore matches PascalCase `GetSystem` | `GetSystem` (Workbench) |
| `file_name` | Matches parameter name `FileName` | `/file/write-mesh` and file I/O commands |

---

## 4. Curated Engineering Summaries & Official Documentation Links

- Every command displays a concise, original plain-language engineering summary in the Command Browser help panel (`command_summaries.py`) — combining catalog descriptions, hand-curated summaries for core commands, and deterministic stage-aware fallbacks so no command ever appears blank.
- Commands backed by official documentation sources expose an **Open Documentation** action that opens only verified `https://` Ansys documentation URLs in your default browser.

---

## 5. Desktop Ergonomics

- **720p Adaptive Layout**: On compact screens (`1280×720`), opening the Command Browser automatically hides an empty Project pane so the editor maintains at least 500 px of working width.
- **Editor Shortcuts**: `Ctrl+N` (new tab), `Ctrl+=` / `Ctrl+-` (font zoom), brace matching, line-specific diagnostic markers, and inline hover tooltips.
- **Bilingual UI & Themes**: Full English and Turkish (`en` / `tr`) translations, System / Light / Dark themes, and persistent preferences (`--profile`).
