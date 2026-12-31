"""Deterministic engineering workflow stage classification for all catalog commands."""

from __future__ import annotations

_MAPDL_SESSION = frozenset({
    "/BATCH", "/CLEAR", "/TITLE", "/FILNAME", "/CONFIG", "/PREP7", "RESUME",
    "SAVE", "FINISH", "/EXIT", "/EOF", "/CWD", "/UNITS", "/NERR", "/STAT",
    "/STATUS", "/SYS", "/GO", "/NOG", "/NOPR", "/GOPR", "/INPUT", "/OUTPUT",
})
_MAPDL_ELEMENTS_MATERIALS = frozenset({
    "ET", "KEYOPT", "R", "RMORE", "RMODIF", "MP", "MPDATA", "MPTEMP", "MPMOD",
    "TB", "TBDATA", "TBTEMP", "TBPT", "MAT", "TYPE", "REAL", "SECTYPE",
    "SECDATA", "SECOFFSET", "SECNUM", "EMODIF", "ETLIST", "MPLIST", "SECLIST",
    "ETDELE", "MPDELE", "TBDELE", "SECREAD", "SECWRITE", "RDELE", "RLIST",
})
_MAPDL_GEOMETRY_MESH = frozenset({
    "K", "KL", "KGEN", "KDELE", "KLIST", "L", "LSTR", "LARC", "LDELE", "LLIST",
    "A", "AL", "ADELE", "ALIST", "V", "VA", "VDELE", "VLIST", "BLC", "BLC4",
    "BLC5", "BLOCK", "CYL", "CYL4", "CYL5", "CYLIND", "SPH", "SPH4", "SPH5",
    "SPHERE", "RECTNG", "PCIRC", "CON4", "CONE", "PRISM", "RPR4", "RPRISM",
    "TORUS", "ESIZE", "LESIZE", "AESIZE", "AMESH", "VMESH", "LMESH", "EMESH",
    "KMESH", "MSHAPE", "MSHKEY", "SMRTSIZE", "N", "E", "EN", "NGEN", "EGEN",
    "NDELE", "EDELE", "NLIST", "ELIST", "CM", "CMSEL", "CMDELE", "CMLIST",
    "CMGRP", "NSEL", "ESEL", "KSEL", "LSEL", "ASEL", "VSEL", "ALLSEL",
    "WPCSYS", "WPOFFS", "WPROTA", "LOCAL", "CSYS", "NUMMRG", "NUMCMP",
    "VGLUE", "AGLUE", "LGLUE", "VSBV", "ASBA", "VADD", "AADD", "VOVLAP",
    "AOVLAP", "VEXT", "AEXT", "VROTAT", "AROTAT", "VSWEEP", "ACLEAR", "VCLEAR",
    "LCLEAR", "ECLEAR", "MOPT", "DESIZE", "LCCAT", "ACCAT",
})
_MAPDL_SOLUTION_LOADS = frozenset({
    "/SOLU", "ANTYPE", "NLGEOM", "PSTRES", "TIMINT", "TRNOPT", "HROPT",
    "HARFRQ", "MODOPT", "MXPAND", "NROPT", "CNVTOL", "LNSRCH", "TIME",
    "NSUBST", "DELTIM", "AUTOTS", "KBC", "EQSLV", "PCGOPT", "D", "DK", "DL",
    "DA", "DDELE", "DLIST", "F", "FK", "FDELE", "FLIST", "SF", "SFA", "SFE",
    "SFL", "SFBEAM", "SFDELE", "SFLIST", "BF", "BFA", "BFE", "BFK", "BFL",
    "BFV", "BFUNIF", "BFDELE", "TUNIF", "TREF", "ACEL", "OMEGA", "IC", "LS",
    "LSWRITE", "LSREAD", "LSDELE", "OUTRES", "OUTPR", "ERESX", "NEQIT", "PRED",
    "ARCLEN", "STABILIZE", "SOLCONTROL", "SSTIF", "LUMPM", "ALPHAD", "BETAD",
    "DMPRAT", "MDAMP", "SPOPT", "SVTYP", "FREQ", "SV", "SED", "CP", "CE",
})
_MAPDL_SOLVE = frozenset({"SOLVE", "LSSOLVE", "PSOLVE", "MSOLVE"})
_MAPDL_POST = frozenset({
    "/POST1", "/POST26", "SET", "SUBSET", "APPEND", "PLNSOL", "PLESOL",
    "PLDISP", "PLVECT", "PLPATH", "PRNSOL", "PRESOL", "PRRSOL", "PRDISP",
    "PRVECT", "PRSECT", "NSOL", "ESOL", "RFORCE", "PLVAR", "PRVAR", "ETABLE",
    "PRETAB", "PLETAB", "PATH", "PDEF", "FSUM", "NFORCE", "*GET", "*VGET",
    "*PLOT", "ANDATA", "ANMODE", "PRITER", "PLLS", "AVPRIN", "RSYS", "LCDEF",
    "LCASE", "LCOPER", "PRNLD", "PRRFOR", "STORE", "LINES", "XVAR",
})


def _has_prefix(path: str, prefixes: tuple[str, ...]) -> bool:
    return any(path == prefix.rstrip("/") or path.startswith(prefix) for prefix in prefixes)


def _has_token(path: str, tokens: tuple[str, ...]) -> bool:
    return any(token in path for token in tokens)


def _classify_fluent_meshing(path: str) -> tuple[str, str, int, str, str]:
    flow = ("fluent-meshing-stages", "Fluent Meshing Workflow")
    if _has_prefix(path, ("/display/", "/views/", "/report/", "/exit")) or path in (
        "switch-to-solution-mode", "/switch-to-solution-mode", "jpeg-hardcopy-quality",
    ):
        return (*flow, 7, "stage-7-display-switch", "7. Display & Switch to Solution")
    if _has_prefix(path, ("/cad-assemblies/", "/geometry/", "/objects/", "/material-point/",
                          "/file/import/")):
        return (*flow, 2, "stage-2-geometry-cad", "2. Geometry & CAD Import")
    if _has_prefix(path, ("/file/", "/parallel/", "/preferences/")):
        return (*flow, 1, "stage-1-session-io", "1. Session & File I/O")
    if _has_prefix(path, ("/size-functions/", "/scoped-sizing/")) or _has_token(
        path, ("size-functions", "sizing")
    ):
        return (*flow, 3, "stage-3-sizing", "3. Global & Local Sizing")
    if _has_prefix(path, ("/boundary/", "/surface/", "/diagnostics/")) or _has_token(
        path, ("surface-mesh", "remesh")
    ):
        return (*flow, 4, "stage-4-surface-mesh", "4. Surface Mesh & Repair")
    if _has_prefix(path, ("/mesh/manage/", "/mesh/modify/")) or _has_token(
        path, ("prism", "region", "zone", "boundary-layer")
    ):
        return (*flow, 5, "stage-5-regions-bl", "5. Regions, Zones & Boundary Layers")
    if _has_prefix(path, ("/mesh/auto-mesh", "/mesh/tet/", "/mesh/poly/", "/mesh/check",
                          "/mesh/improve", "/mesh/")):
        return (*flow, 6, "stage-6-volume-mesh", "6. Volume Mesh & Quality")
    if "import" in path:
        return (*flow, 2, "stage-2-geometry-cad", "2. Geometry & CAD Import")
    return (*flow, 7, "stage-7-display-switch", "7. Display & Switch to Solution")


def _classify_fluent_solution(path: str) -> tuple[str, str, int, str, str]:
    flow = ("fluent-solution-stages", "Fluent Solution Workflow")
    if _has_prefix(path, ("/file/", "/parallel/", "/preferences/")) or path in (
        "cd", "!cd", "?", "ti-menu-load-string",
    ):
        return (*flow, 1, "stage-1-case-session", "1. Case, Data & Session")
    if _has_prefix(path, ("/mesh/", "/adapt/", "/turbo-setup/")) or _has_token(
        path, ("mesh-interfaces", "dynamic-mesh")
    ):
        return (*flow, 2, "stage-2-mesh-domain", "2. Mesh & Domain")
    if _has_prefix(path, (
        "/define/models/", "/define/materials/", "/define/named-expressions/",
        "/define/parameters/", "/define/phases/", "/define/operating-conditions/",
        "/define/user-defined/", "/define/custom-field-functions/", "/define/units",
        "/parametric-study/", "/continuous-fiber/",
    )):
        return (*flow, 3, "stage-3-models-materials", "3. Models, Materials & Parameters")
    if _has_prefix(path, (
        "/define/boundary-conditions/", "/define/periodic-conditions/",
        "/define/profiles/", "/define/turbulence-expert/", "/define/", "/boundary/",
    )) or _has_token(path, ("extrapolate", "pressure-outlet")):
        return (*flow, 4, "stage-4-boundary-zones", "4. Boundary & Cell Zone Conditions")
    if _has_prefix(path, (
        "/solve/set/", "/solve/monitors/", "/solve/report-", "/solve/convergence",
        "/solve/cell-registers/", "/solve/execute-commands/", "/adjoint/",
    )):
        return (*flow, 5, "stage-5-solver-monitors", "5. Solver Controls & Monitors")
    if _has_prefix(path, (
        "/solve/initialize/", "/solve/patch", "/solve/iterate",
        "/solve/dual-time-iterate", "/solve/",
    )):
        return (*flow, 6, "stage-6-initialize-solve", "6. Initialize & Solve")
    if _has_prefix(path, (
        "/surface/", "/display/", "/plot/", "/report/", "/views/", "/export/",
        "/exit", "/close-fluent", "/transient-post-processing/", "/turbo-post/",
    )):
        return (*flow, 7, "stage-7-post-export", "7. Post-Processing, Reports & Export")
    return (*flow, 7, "stage-7-post-export", "7. Post-Processing, Reports & Export")


def _classify_mapdl(raw_path: str) -> tuple[str, str, int, str, str]:
    flow = ("mapdl-engineering-stages", "Mechanical APDL Workflow")
    name = raw_path.strip().upper()
    if name in _MAPDL_SESSION:
        return (*flow, 1, "stage-1-session-prep", "1. Session & Preprocessor Control")
    if name in _MAPDL_ELEMENTS_MATERIALS:
        return (*flow, 2, "stage-2-elements-materials", "2. Elements, Materials & Sections")
    if name in _MAPDL_GEOMETRY_MESH or name.startswith(("BLC", "CYL", "SPH")):
        return (*flow, 3, "stage-3-geometry-meshing", "3. Geometry, Selection & Meshing")
    if name in _MAPDL_SOLUTION_LOADS:
        return (*flow, 4, "stage-4-solution-loads", "4. Solution Setup & Loads")
    if name in _MAPDL_SOLVE:
        return (*flow, 5, "stage-5-solve", "5. Solve")
    if name in _MAPDL_POST:
        return (*flow, 6, "stage-6-post-processing", "6. Post-Processing (/POST1 & /POST26)")
    return (*flow, 7, "stage-7-scripting-utils", "7. APDL Scripting, Graphics & Utilities")


def _classify_icem(path: str) -> tuple[str, str, int, str, str]:
    flow = ("icem-engineering-stages", "ICEM CFD Workflow")
    if _has_token(path, (
        "open", "save", "load", "unload", "read", "write", "import", "export",
        "project", "terminate", "exit", "argv", "_app", "init", "file",
    )):
        return (*flow, 1, "stage-1-session-io", "1. Session & Project I/O")
    if _has_token(path, (
        "geo", "topo", "point", "curve", "surface", "body", "part", "csystem",
        "coords", "vertex", "vertices", "loop", "facet", "tetin", "cad",
    )):
        return (*flow, 2, "stage-2-geometry-topo", "2. Geometry & Topology")
    if _has_token(path, (
        "hex", "block", "size", "sizing", "density", "spacing", "ratio", "law",
        "edge_params", "premesh",
    )):
        return (*flow, 3, "stage-3-blocking-sizing", "3. Blocking & Sizing")
    if _has_token(path, (
        "check", "diag", "quality", "fix", "repair", "clean", "orphan",
        "duplicate", "intersect", "count",
    )):
        return (*flow, 5, "stage-5-quality-repair", "5. Quality, Diagnostics & Repair")
    if _has_token(path, (
        "mesh", "uns", "tetra", "prism", "quad", "tri", "octree", "node",
        "elem", "domain", "smooth", "refine", "split", "merge", "convert",
        "change_", "delete", "move",
    )):
        return (*flow, 4, "stage-4-mesh-gen", "4. Mesh Generation & Editing")
    return (*flow, 6, "stage-6-output-utils", "6. Output, Display & Utilities")


def _classify_other_product(product: str, raw_path: str) -> tuple[str, str, int, str, str]:
    low = raw_path.casefold()
    if product == "workbench":
        flow = ("workbench-engineering-stages", "Workbench Workflow")
        if _has_token(low, ("open", "template", "createsystem", "getsystem", "getcontainer")):
            return (*flow, 1, "stage-1-project-setup", "1. Project & System Setup")
        if _has_token(low, ("edit", "sendcommand", "exit")):
            return (*flow, 2, "stage-2-component-commands", "2. Component Editing & Commands")
        return (*flow, 3, "stage-3-save-export", "3. Save & Export")
    if product == "cfd-post":
        flow = ("cfd-post-engineering-stages", "CFD-Post Workflow")
        if _has_token(low, ("load", "import", "readsession", "readstate")):
            return (*flow, 1, "stage-1-load-session", "1. Load & Session Control")
        if _has_token(low, ("calculate", "turbo")):
            return (*flow, 2, "stage-2-analysis-calc", "2. Analysis, Turbo & Calculations")
        return (*flow, 3, "stage-3-charts-export", "3. Charts, Export & State Save")
    if product == "cfx":
        flow = ("cfx-engineering-stages", "CFX Workflow")
        if _has_token(low, ("import", "load")):
            return (*flow, 1, "stage-1-mesh-load", "1. Mesh Import & Load")
        return (*flow, 2, "stage-2-physics-cleanup", "2. Physics, Objects & Cleanup")
    if product == "aedt":
        flow = ("aedt-engineering-stages", "AEDT Workflow")
        if _has_token(low, ("project", "design", "editor")) and "analyze" not in low and "save" not in low:
            return (*flow, 1, "stage-1-project-design", "1. Project & Design Setup")
        if _has_token(low, ("prop", "childobject")):
            return (*flow, 2, "stage-2-properties-setup", "2. Properties & Boundaries")
        return (*flow, 3, "stage-3-solve-save", "3. Solve & Save")
    if product == "aqwa":
        return ("aqwa-engineering-stages", "AQWA Workflow", 1,
                "stage-1-environment-globals", "1. Environment & Global Parameters")
    if product == "turbo-grid":
        flow = ("turbo-grid-engineering-stages", "TurboGrid Workflow")
        if _has_token(low, ("session", "read", "tetin")):
            return (*flow, 1, "stage-1-session-geometry", "1. Session & Geometry Input")
        if _has_token(low, ("mesh", "blade")):
            return (*flow, 2, "stage-2-blade-mesh", "2. Blade & Mesh Generation")
        return (*flow, 3, "stage-3-analysis-export", "3. Analysis, Charts & State")
    if product == "system-coupling":
        flow = ("system-coupling-engineering-stages", "System Coupling Workflow")
        if _has_token(low, ("participant", "interface", "datatransfer")):
            return (*flow, 1, "stage-1-participants", "1. Participants & Interfaces")
        if _has_token(low, ("printsetup", "initialize", "solve", "step")):
            return (*flow, 2, "stage-2-initialize-solve", "2. Setup, Initialize & Solve")
        return (*flow, 3, "stage-3-restart-shutdown", "3. Restart & Shutdown")
    if product == "mechanical":
        flow = ("mechanical-engineering-stages", "Mechanical Workflow")
        if _has_token(low, ("namedselection", "analysis")):
            return (*flow, 1, "stage-1-model-setup", "1. Model & Analysis Setup")
        if "mesh" in low:
            return (*flow, 2, "stage-2-meshing", "2. Meshing")
        if _has_token(low, ("support", "force", "load")) and "reaction" not in low:
            return (*flow, 3, "stage-3-bc-loads", "3. Boundary Conditions & Loads")
        if low.endswith(".solve"):
            return (*flow, 4, "stage-4-solve", "4. Solve")
        return (*flow, 5, "stage-5-post-results", "5. Post-Processing & Results")
    label = (product or "general").replace("-", " ").title()
    flow = (f"{product or 'general'}-engineering-stages", f"{label} Workflow")
    if _has_token(low, ("open", "load", "read", "import", "create", "new")):
        return (*flow, 1, "stage-1-session-geometry", "1. Session & Geometry")
    if _has_token(low, ("solve", "run", "export", "save", "write", "exit")):
        return (*flow, 3, "stage-3-solve-export", "3. Solve & Export")
    return (*flow, 2, "stage-2-setup-operations", "2. Setup & Operations")


def classify_command_stage(row: dict) -> tuple[str, str, int, str, str]:
    """Return deterministic (flow_id, flow_label, stage_order, stage_id, stage_label)."""
    product = str(row.get("product_id") or "").casefold()
    mode = str(row.get("mode_scope") or "").casefold()
    raw_path = str(row.get("command_path") or "")
    path = raw_path.casefold()
    if product == "fluent":
        if mode == "meshing":
            return _classify_fluent_meshing(path)
        return _classify_fluent_solution(path)
    if product == "mechanical-apdl":
        return _classify_mapdl(raw_path)
    if product == "icem":
        return _classify_icem(path)
    return _classify_other_product(product, raw_path)
