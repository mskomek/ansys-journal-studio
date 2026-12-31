# Fluent Meshing and Solution Guide

This walkthrough shows how to build both a **Fluent Meshing** journal and a **Fluent Solution** journal from scratch in ANSYS Journal Studio using the numbered **Workflow** view, **Smart Search**, and **Edit & Insert**.

---

## Part 1: Building a Fluent Meshing Journal

### Step 1 — Set Up the Editor Context

1. Create a new document (`Ctrl+N`) or open the **Template Gallery** and select the **Fluent 2025 R2 Meshing TUI** template (`.jou`).
2. In the toolbar, confirm:
   - **Product**: `Fluent`
   - **Release**: `25.2` (or your target release: `24.2`, `25.1`, `26.1`)
3. Open the **Command Browser** pane, keep the view on **Workflow**, and set the mode filter to **Meshing**.

### Step 2 — Follow the 7 Numbered Meshing Stages Top-to-Bottom

In **Workflow** view, Fluent Meshing commands are deterministically organized in engineering execution order:

| Stage | Purpose | Example Commands |
| --- | --- | --- |
| **1. Session & File I/O** | Pin TUI version, disable overwrite prompts, start transcript, write mesh | `/file/set-tui-version`, `/file/confirm-overwrite?`, `/file/start-transcript`, `/file/write-mesh` |
| **2. Geometry & CAD Import** | Import CAD assemblies, define material points, manage geometry objects | `/file/import/cad-options/...`, `/cad-assemblies/...`, `/material-point/...` |
| **3. Global & Local Sizing** | Configure global size functions and scoped local sizing controls | `/size-functions/...`, `/scoped-sizing/...` |
| **4. Surface Mesh & Repair** | Generate, inspect, and repair surface meshes and boundary faces | `/surface/...`, `/boundary/...`, `/diagnostics/...` |
| **5. Regions, Zones & Boundary Layers** | Define fluid/solid regions, boundary zones, and prism/boundary layers | `/mesh/manage/...`, `/mesh/modify/...` |
| **6. Volume Mesh & Quality** | Run automatic volume meshing (`poly-hexcore`, `tet`, `poly`), check and improve quality | `/mesh/auto-mesh`, `/mesh/check`, `/mesh/improve/...` |
| **7. Display & Switch to Solution** | Transfer the completed mesh to Fluent Solution mode or exit cleanly | `switch-to-solution-mode`, `/exit` |

### Step 3 — Insert Commands with Smart Search + Edit & Insert

Instead of memorizing exact TUI slashes and hyphens, type natural terms in the **Command Browser** search box:

1. Type `transcript` → select `/file/start-transcript` → click **Edit & Insert**.
   - Keep or edit `FileName` (default `"fluent-run.trn"`), verify the live preview, and click **Insert**.
2. Type `confirm overwrite` → select `/file/confirm-overwrite?` → **Insert** (`/file/confirm-overwrite? yes`).
3. Navigate to **Stage 6. Volume Mesh & Quality** (or search `auto_mesh`) → select `/mesh/auto-mesh` → click **Edit & Insert**.
   - Pick the fill method (default `poly-hexcore`) or enter a custom value if your workflow uses a specialized option.
4. Type `write_mesh` (underscores automatically match hyphens!) → select `/file/write-mesh` → click **Edit & Insert**.
   - Change `FileName` to `"pipe_mesh.msh.h5"` and click **Insert**.
5. Expand **Stage 7. Display & Switch to Solution** → insert `switch-to-solution-mode` (to continue in the same session) or `/exit yes` (for a standalone meshing batch job).

### Example Fluent Meshing Journal Skeleton

```scheme
; Fluent 2025 R2 Meshing Batch Journal
/file/set-tui-version "25.2"
/file/start-transcript "meshing-run.trn"
/file/confirm-overwrite? yes

; --- Stage 2–5: Geometry, Sizing, Surface Mesh & Regions ---
; (Insert your site/case-specific CAD import, sizing, and region commands here)

; --- Stage 6: Volume Mesh & Output ---
/mesh/auto-mesh poly-hexcore
/file/write-mesh "pipe_mesh.msh.h5"

; --- Stage 7: Transition or Clean Exit ---
switch-to-solution-mode
```

---

## Part 2: Building a Fluent Solution Journal

Switch the Command Browser mode filter to **Solution** (or open `examples/fluent_25r2_pipe_flow/pipe_flow.jou`). Fluent Solution commands follow 7 top-to-bottom stages:

1. **1. Case, Data & Session** — `/file/set-tui-version`, `/file/confirm-overwrite?`, `/file/read-case`, `/file/write-case`, `/file/write-case-data`
2. **2. Mesh & Domain** — mesh check, scale, interfaces, dynamic mesh, adaption
3. **3. Models, Materials & Parameters** — `/define/models/energy`, `/define/models/viscous/kw-sst?`, materials, named expressions
4. **4. Boundary & Cell Zone Conditions** — `/define/boundary-conditions/zone-type`, profiles, periodic conditions
5. **5. Solver Controls & Monitors** — `/solve/monitors/residual/print?`, `/solve/monitors/residual/plot?`, convergence criteria
6. **6. Initialize & Solve** — `/solve/initialize/hyb-initialization`, `/solve/initialize/initialize-flow`, `/solve/iterate`
7. **7. Post-Processing, Reports & Export** — surfaces, plots, reports, `/export/...`, `/exit`

### Quick Smart-Search Recipe for a Complete Solution Journal

| What you want to do | Type in Search | Command Found | Rendered TUI Output |
| --- | --- | --- | --- |
| Start console log | `transcript` | `/file/start-transcript` | `/file/start-transcript "fluent-run.trn"` |
| Enable heat transfer | `energy` | `/define/models/energy` | `/define/models/energy yes` |
| Enable k-omega SST | `sst turbulence` | `/define/models/viscous/kw-sst?` | `/define/models/viscous/kw-sst? yes` |
| Set inlet BC type | `boundary condition` | `/define/boundary-conditions/zone-type` | `/define/boundary-conditions/zone-type "inlet" velocity-inlet` |
| Print residuals | `residual print` | `/solve/monitors/residual/print?` | `/solve/monitors/residual/print? yes` |
| Hybrid initialization | `hybrid initialization` | `/solve/initialize/hyb-initialization` | `/solve/initialize/hyb-initialization` |
| Run iterations | `convergence iterate` | `/solve/iterate` | `/solve/iterate 200` |
| Save case & data | `save case` | `/file/write-case-data` | `/file/write-case-data "pipe_flow_out.cas.h5"` |
| Exit cleanly | `exit` | `/exit` | `/exit yes` |

### Complete Annotated Fluent Solution Example

```scheme
; Batch execution example (4 CPU cores, 3D double precision, headless):
;   fluent 3ddp -g -t4 -i pipe_flow.jou

; --- 1. Session & Release Compatibility ---
/file/set-tui-version "25.2"
/file/confirm-overwrite? yes
/file/start-transcript "pipe_flow.trn"

; --- 2. Case Input ---
/file/read-case "pipe_flow.cas.h5"

; --- 3. Physics & Turbulence ---
/define/models/energy yes
/define/models/viscous/kw-sst? yes

; --- 4. Boundary Conditions ---
/define/boundary-conditions/zone-type "inlet" velocity-inlet

; --- 5. Solver Monitors ---
/solve/monitors/residual/print? yes
/solve/monitors/residual/plot? no

; --- 6. Initialize & Solve ---
/solve/initialize/hyb-initialization
/solve/iterate 200

; --- 7. Write Case & Data + Clean Exit ---
/file/write-case-data "pipe_flow_out.cas.h5"
/exit yes
```

### Pre-Flight Linting Checklist

Before submitting the `.jou` file to a cluster, run **Lint Current** (and optionally enable **Lint → Command Checks**):

- Confirm there are no hardcoded Windows paths (e.g., `C:\Users\...`) that will fail on Linux HPC nodes.
- Confirm `/file/confirm-overwrite? yes` and `/exit yes` are present so batch runs never hang waiting for interactive confirmation.
- Check for release-specific version-boundary warnings if targeting `24.2`, `25.1`, `25.2`, or `26.1`.
