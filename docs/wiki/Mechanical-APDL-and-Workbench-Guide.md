# Mechanical APDL, Workbench, and CFD-Post Guide

Beyond Fluent, ANSYS Journal Studio provides dedicated dialects, workflow stages, starter templates, and linting for **Mechanical APDL (`.mac`)**, **Workbench (`.wbjn`)**, and **CFD-Post (`.cse`)**.

---

## 1. Mechanical APDL (`.mac`)

### Workflow Stages

Select **Product: MAPDL** in the toolbar and open the **Command Browser** in **Workflow** view. All MAPDL commands are organized into 7 sequential engineering stages:

1. **1. Session & Preprocessor Control** — `/BATCH`, `/CLEAR`, `/TITLE`, `/UNITS`, `/PREP7`, `RESUME`, `SAVE`, `FINISH`, `/EXIT`
2. **2. Elements, Materials & Sections** — `ET`, `KEYOPT`, `R`, `MP`, `MPDATA`, `TB`, `SECTYPE`, `SECDATA`
3. **3. Geometry, Selection & Meshing** — `K`, `L`, `A`, `V`, `BLOCK`, `CYLIND`, `ESIZE`, `LMESH`, `AMESH`, `VMESH`, `NSEL`, `ESEL`, `ALLSEL`
4. **4. Solution Setup & Loads** — `/SOLU`, `ANTYPE`, `NLGEOM`, `MODOPT`, `HARFRQ`, `TIME`, `DELTIM`, `D`, `F`, `SF`, `BF`, `OUTRES`
5. **5. Solve** — `SOLVE`, `LSSOLVE`, `PSOLVE`, `MSOLVE`
6. **6. Post-Processing (`/POST1` & `/POST26`)** — `/POST1`, `/POST26`, `SET`, `PLNSOL`, `PLESOL`, `PRNSOL`, `ETABLE`, `*GET`
7. **7. APDL Scripting, Graphics & Utilities** — control flow, macros, utility commands

### Analysis Types (`ANTYPE`)

Use **Edit & Insert** on `ANTYPE` (or type `analysis type` in Smart Search) to switch cleanly between structural/thermal analysis types:

| Analysis Type | APDL Setup Pattern | Key Stage 4 Commands |
| --- | --- | --- |
| **Static** | `ANTYPE,STATIC` | `NLGEOM`, `NSUBST`, `AUTOTS`, `D`, `F`, `SF` |
| **Modal** | `ANTYPE,MODAL` | `MODOPT,LANB,<nmodes>`, `MXPAND,<nmodes>`, `D` |
| **Harmonic** | `ANTYPE,HARMIC` | `HROPT`, `HARFRQ,<fmin>,<fmax>`, `NSUBST`, `KBC`, `F` |
| **Transient** | `ANTYPE,TRANS` | `TRNOPT`, `TIMINT`, `TIME`, `DELTIM`, `AUTOTS`, `IC` |

### Starter Template & Complete Example

Open the **Template Gallery** → **MAPDL 2025 R2 Static Structural** (or inspect `examples/mapdl_25r2_cantilever_beam/cantilever_beam.mac`):

```apdl
! Batch execution:
!   mapdl -b -i cantilever_beam.mac -o cantilever_beam.out

/BATCH
/CLEAR
/TITLE,Cantilever Beam Static Structural Analysis (25.2)
/UNITS,SI

/PREP7
ET,1,BEAM4
R,1,5.0e-3,4.167e-6,1.042e-6,0.10,0.05
MP,EX,1,2.1e11
MP,PRXY,1,0.3

K,1,0,0,0
K,2,1.0,0,0
L,1,2

ESIZE,0.05
LMESH,ALL
FINISH

/SOLUTION
ANTYPE,STATIC
NSEL,S,LOC,X,0
D,ALL,ALL,0
NSEL,S,LOC,X,1.0
F,ALL,FY,-1000
ALLSEL
SOLVE
FINISH

/POST1
SET,LAST
PLNSOL,U,SUM
SAVE,cantilever_beam,db
FINISH
```

### Stock Choices vs. Custom Parameters in `Edit & Insert`

When using **Edit & Insert** (`CommandEditDialog`):
- **Verified parameters** show typed inputs (integer, decimal, path, enum dropdowns) with evidenced defaults and units.
- **Custom enum values**: If a choice parameter needs a solver option outside the shipped stock list (for example, a specialized element type or solver keyword), you can type a custom value directly into the editable choice field. The dialog validates that it contains no control characters, previews the rendered line, and marks the provenance as `custom` with a non-blocking warning.
- **Custom arguments on unverified TUI/APDL commands**: For catalog commands whose full signature is still `unknown`, you can enter raw comma-separated APDL arguments (rendered as `CMD,arg1,arg2`) or space-separated TUI arguments (rendered as `/cmd arg1 arg2`), or insert an explicitly labeled draft comment (`! Unverified command: ...`).

---

## 2. Ansys Workbench (`.wbjn`)

Workbench journals use IronPython syntax and are organized into 3 workflow stages:

1. **1. Project & System Setup** — `Open`, `GetTemplate`, `template1.CreateSystem`, `GetSystem`, `system1.GetContainer`
2. **2. Component Editing & Commands** — `setup1.Edit`, `setup1.SendCommand`, `setup1.Exit`
3. **3. Save & Export** — `Save`

### Tip: Embedded Solver Linting

When a `.wbjn` script calls `setup1.SendCommand(Command=...)` with embedded Fluent TUI commands, ANSYS Journal Studio automatically extracts and lints the embedded command string as well as the surrounding Workbench Python code.

### Example Workbench Fluid Study (`examples/workbench_25r2_fluid_study/fluid_study.wbjn`)

```python
# encoding: utf-8
# Batch execution:
#   runwb2 -B -R fluid_study.wbjn

SetScriptVersion(Version="25.2")

template1 = GetTemplate(Template="FLUENT")
system1 = CreateSystem(template1)

setup1 = system1.GetContainer(ComponentName="Setup")
setup1.SendCommand(
    Command=(
        '/file/set-tui-version "25.2"\n'
        "/file/confirm-overwrite yes\n"
        "/file/read-case pipe_flow.cas.h5\n"
        "/define/models/viscous/kw-sst yes\n"
        "/solve/initialize/hyb-initialization\n"
        "/solve/iterate 200\n"
        "/file/write-case-data pipe_flow_out.cas.h5\n"
        "/exit yes"
    )
)

Save(Overwrite=True)
```

---

## 3. CFD-Post Session Files (`.cse`)

CFD-Post session files use CCL (CFX Command Language) syntax and are organized into 3 workflow stages:

1. **1. Load & Session Control** — `>load`, `>import`, `>readsession`, `>readstate`
2. **2. Analysis, Turbo & Calculations** — `>turbo init`, `>turbo more vars`, calculations
3. **3. Charts, Export & State Save** — `>chart`, `>print`, `>savestate`, `>delete`

### Example CFD-Post Automated Report (`examples/cfd_post_25r2_summary/summary_report.cse`)

```text
# Batch execution:
#   cfdpost -batch summary_report.cse

COMMAND FILE:
  CFD-Post

  > load filename=pipe_flow_out.cas.h5

  PLANE: MidPlane
    Domain List = /DOMAIN GROUP:All Domains
    Option = XY Plane
    Z = 0.0 [m]
  END

  CONTOUR: PressureContour
    Domain List = /DOMAIN GROUP:All Domains
    Location List = MidPlane
    Variable = Pressure
    Number of Contours = 21
  END

  CONTOUR: VelocityContour
    Domain List = /DOMAIN GROUP:All Domains
    Location List = MidPlane
    Variable = Velocity
    Number of Contours = 21
  END
END

>quit
```

Use **Template Gallery** to preview and open starters for all of these dialects (`.jou`, `.mac`, `.wbjn`, `.cse`) with automatic extension preservation when saving.
