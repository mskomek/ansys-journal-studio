"""Original plain-language engineering summaries and official doc URL helpers."""

from __future__ import annotations

from ansys_journal_studio.core.commands.stage_classifier import classify_command_stage

_LANGUAGE_LABELS: dict[str, str] = {
    "tui": "the Fluent TUI",
    "scheme": "Fluent Scheme",
    "apdl": "Mechanical APDL",
    "python": "the Python scripting API",
    "cfd-post": "CFD-Post CCL",
    "ccl": "CCL",
    "icem-tcl": "ICEM CFD Tcl",
    "turbo-grid-ccl": "TurboGrid CCL",
    "aqwa-record": "the AQWA input deck",
    "system-coupling": "the System Coupling Python API",
}

# Original 1-line engineering summaries for verified commands that lack an
# explicit description in the shipped catalog. Keyed by (product_id, command_path).
_CURATED_SUMMARIES: dict[tuple[str, str], str] = {
    # AEDT
    ("aedt", "oDesktop.NewProject"): (
        "Creates a new empty Ansys Electronics Desktop project in the active session."
    ),
    ("aedt", "oDesktop.OpenProject"): (
        "Opens an existing Ansys Electronics Desktop project file from disk."
    ),
    ("aedt", "oProject.InsertDesign"): (
        "Inserts a new design (such as HFSS, Maxwell, or Icepak) with the chosen solution type."
    ),
    ("aedt", "oProject.SetActiveDesign"): (
        "Switches the active design context inside the current AEDT project."
    ),
    ("aedt", "oDesign.SetActiveEditor"): (
        "Activates a specific editor (for example 3D Modeler) for the current design."
    ),
    ("aedt", "oProject.Save"): (
        "Saves the active AEDT project to its current file path."
    ),
    ("aedt", "oProject.SaveAs"): (
        "Saves the active AEDT project to a new file path, optionally overwriting an existing file."
    ),
    ("aedt", "oProject.AnalyzeAll"): (
        "Runs all enabled analysis setups in the active AEDT project."
    ),
    ("aedt", "oDesktop.GetActiveProject"): (
        "Returns a handle to the currently active AEDT project."
    ),
    ("aedt", "p.GetChildObject"): (
        "Retrieves a child object handle from the design hierarchy by its object path."
    ),
    ("aedt", "port.GetPropNames"): (
        "Lists available property names on the target AEDT object, optionally including read-only entries."
    ),
    ("aedt", "port.GetPropValue"): (
        "Reads the current value of a named property on the target AEDT object."
    ),
    ("aedt", "port.SetPropValue"): (
        "Assigns a new value to a named property on the target AEDT object."
    ),
    ("aedt", "oProject.GetProperties"): (
        "Returns property names for a given property tab and server in the active AEDT project."
    ),
    # AQWA
    ("aqwa", "DPTH"): (
        "Defines the water depth for the hydrodynamic model in SI units."
    ),
    ("aqwa", "DENS"): (
        "Defines the fluid mass density for hydrodynamic calculations in SI units."
    ),
    ("aqwa", "ACCG"): (
        "Defines the gravitational acceleration magnitude for the hydrodynamic analysis in SI units."
    ),
    # CFD-Post
    ("cfd-post", ">load"): (
        "Loads a simulation results file (and optional timestep) into the CFD-Post session."
    ),
    ("cfd-post", ">readsession"): (
        "Plays back a CFD-Post session (.cse) command file."
    ),
    ("cfd-post", ">savestate"): (
        "Saves the current CFD-Post view, objects, and settings to a state file."
    ),
    ("cfd-post", ">readstate"): (
        "Restores a previously saved CFD-Post state file into the session."
    ),
    ("cfd-post", ">print"): (
        "Exports the current CFD-Post viewer image to an image file."
    ),
    ("cfd-post", ">chart"): (
        "Generates or updates a named chart object in CFD-Post."
    ),
    ("cfd-post", ">import"): (
        "Imports external geometry or field data into the CFD-Post session."
    ),
    ("cfd-post", ">delete"): (
        "Removes one or more named objects from the CFD-Post session."
    ),
    ("cfd-post", ">turbo init"): (
        "Initializes turbomachinery post-processing mode and blade-passage coordinates."
    ),
    ("cfd-post", ">turbo more vars"): (
        "Computes additional turbomachinery-specific derived flow variables."
    ),
    # Fluent
    ("fluent", "/define/boundary-conditions/zone-type"): (
        "Sets or changes the boundary condition zone type assigned to a named boundary."
    ),
    ("fluent", "/define/models/energy"): (
        "Enables or disables the energy equation for heat transfer and compressible flow."
    ),
    ("fluent", "/define/models/viscous/kw-sst?"): (
        "Enables or disables the k-omega SST (Shear Stress Transport) turbulence model."
    ),
    ("fluent", "/exit"): (
        "Terminates the Fluent session, optionally confirming exit without prompting."
    ),
    ("fluent", "/file/confirm-overwrite?"): (
        "Controls whether Fluent prompts before overwriting existing output files in batch runs."
    ),
    ("fluent", "/file/start-transcript"): (
        "Begins recording TUI input and solver console output to a transcript log file."
    ),
    ("fluent", "/file/write-case"): (
        "Saves or writes the current mesh and model setup to a Fluent case file."
    ),
    ("fluent", "/file/write-case-data"): (
        "Saves or writes both the case setup and current flow-field solution data to disk."
    ),
    ("fluent", "/file/write-mesh"): (
        "Saves or writes the generated Fluent Meshing surface or volume mesh to a mesh file."
    ),
    ("fluent", "/mesh/auto-mesh"): (
        "Generates the volume mesh in Fluent Meshing using the selected fill method."
    ),
    ("fluent", "/solve/initialize/hyb-initialization"): (
        "Runs hybrid initialization to compute an initial flow field before solver iterations."
    ),
    ("fluent", "/solve/initialize/initialize-flow"): (
        "Applies standard flow-field initialization using the configured reference values."
    ),
    ("fluent", "/solve/iterate"): (
        "Runs solver iterations toward flow-field convergence for a specified number of steps."
    ),
    ("fluent", "/solve/monitors/residual/plot?"): (
        "Toggles graphical plotting of equation residuals during solver iterations."
    ),
    ("fluent", "/solve/monitors/residual/print?"): (
        "Toggles printing of equation residuals to the solver console each iteration."
    ),
    ("fluent", "switch-to-solution-mode"): (
        "Transfers the completed mesh from Fluent Meshing mode into Fluent Solution mode."
    ),
    ("fluent", "cd"): (
        "Changes the current working directory inside the Fluent session."
    ),
    ("fluent", "!cd"): (
        "Invokes the shell directory change command from the Fluent TUI prompt."
    ),
    ("fluent", "?"): (
        "Lists available submenus and commands at the current Fluent TUI menu level."
    ),
    ("fluent", "ti-menu-load-string"): (
        "Executes a Fluent TUI command string from Scheme code."
    ),
    # ICEM CFD
    ("icem", "ic_geo_new_family"): (
        "Creates a new geometry or mesh family (part grouping) in ICEM CFD."
    ),
    ("icem", "ic_geo_cre_pnt"): (
        "Creates a geometric point in a specified family at given coordinates."
    ),
    ("icem", "ic_load_tetin"): (
        "Loads one or more ICEM CFD .tin geometry (tetin) files into the session."
    ),
    ("icem", "ic_save_tetin"): (
        "Saves the current ICEM CFD geometry to a .tin (tetin) file."
    ),
    ("icem", "ic_uns_load"): (
        "Loads an unstructured mesh (.uns) file into the ICEM CFD session."
    ),
    ("icem", "ic_save_unstruct"): (
        "Writes the current unstructured mesh to an .uns file on disk."
    ),
    ("icem", "ic_unload_mesh"): (
        "Clears the currently loaded mesh from ICEM CFD memory."
    ),
    ("icem", "ic_set_max_map_size"): (
        "Configures the maximum map size limit for an ICEM CFD internal resource."
    ),
    ("icem", "ic_convert_struct_to_unstruct"): (
        "Converts structured hexahedral blocking domains into an unstructured mesh file."
    ),
    ("icem", "ic_file_is_ascii"): (
        "Checks whether a specified file is stored in ASCII text format."
    ),
    ("icem", "ic_rename_family"): (
        "Renames an existing geometry or mesh family in ICEM CFD."
    ),
    ("icem", "ic_write_file"): (
        "Writes text content directly to a file from an ICEM CFD Tcl script."
    ),
    ("icem", "ic_run_application_batch"): (
        "Launches an ICEM CFD or external helper executable in batch mode with arguments and logging."
    ),
    ("icem", "ic_stopwatch_get_elapsed"): (
        "Returns elapsed wall-clock time from the ICEM CFD internal timer."
    ),
    ("icem", "ic_hex_split_edge"): (
        "Splits a hexahedral blocking edge at a specified parametric location."
    ),
    ("icem", "ic_hex_set_family_projection"): (
        "Enables or disables geometry projection onto a part family during hexahedral blocking."
    ),
    # Mechanical
    ("mechanical", "Model.Mesh.GenerateMesh"): (
        "Generates the finite element mesh for the Mechanical model."
    ),
    ("mechanical", "Model.Analyses[0].AddFixedSupport"): (
        "Adds a fixed structural support boundary condition to the first analysis."
    ),
    ("mechanical", "Model.Analyses[0].Solution.AddDirectionalDeformation"): (
        "Adds a directional deformation result object to the analysis solution."
    ),
    ("mechanical", "Model.Analyses[0].Solution.AddTotalDeformation"): (
        "Adds a total deformation result object to the analysis solution."
    ),
    ("mechanical", "Model.Analyses[0].Solution.AddForceReaction"): (
        "Adds a force reaction probe to the analysis solution."
    ),
    ("mechanical", "Model.AddStaticStructuralAnalysis"): (
        "Inserts a new Static Structural analysis system into the Mechanical model tree."
    ),
    ("mechanical", "Model.AddNamedSelection"): (
        "Creates a new Named Selection group for geometry or mesh entities."
    ),
    ("mechanical", "Model.Analyses[0].AddForce"): (
        "Adds an external force load to the first analysis."
    ),
    ("mechanical", "Model.Analyses[0].Solution.AddEquivalentStress"): (
        "Adds an equivalent (von Mises) stress result object to the analysis solution."
    ),
    ("mechanical", "Model.Analyses[0].Solve"): (
        "Solves the first analysis in Mechanical, optionally waiting for completion."
    ),
    ("mechanical", "Model.Analyses[0].Solution.EvaluateAllResults"): (
        "Evaluates all queued post-processing result objects in the solution."
    ),
    # Mechanical APDL
    ("mechanical-apdl", "ERESX"): (
        "Controls whether integration-point results are extrapolated or copied directly to element nodes."
    ),
    ("mechanical-apdl", "TREF"): (
        "Sets the global reference temperature used for thermal strain calculations."
    ),
    # System Coupling
    ("system-coupling", "AddAerodampingDataTransfers"): (
        "Creates coupled data transfers for aerodamping analysis across a coupling interface."
    ),
    # TurboGrid
    ("turbo-grid", ">mesh"): (
        "Generates the turbomachinery passage mesh in TurboGrid."
    ),
    ("turbo-grid", ">saveblade"): (
        "Exports blade geometry data from TurboGrid to a file."
    ),
    ("turbo-grid", ">tetin"): (
        "Imports or loads an ICEM CFD tetin geometry file into TurboGrid."
    ),
    ("turbo-grid", ">readsession"): (
        "Executes a TurboGrid session command file."
    ),
    ("turbo-grid", ">savestate"): (
        "Saves the current TurboGrid setup and mesh settings to a state file."
    ),
    ("turbo-grid", ">print"): (
        "Saves the current TurboGrid viewport image to a file."
    ),
    ("turbo-grid", ">chart"): (
        "Creates or updates a named chart in TurboGrid."
    ),
    ("turbo-grid", ">delete"): (
        "Deletes one or more named objects from the TurboGrid session."
    ),
    ("turbo-grid", ">session stop"): (
        "Stops recording the active TurboGrid session file."
    ),
    # Workbench
    ("workbench", "GetTemplate"): (
        "Retrieves a Workbench analysis system template (such as Fluent or Static Structural) by name."
    ),
    ("workbench", "GetSystem"): (
        "Looks up an existing Workbench project schematic system by its name."
    ),
    ("workbench", "Open"): (
        "Opens an existing Ansys Workbench project (.wbpj) file."
    ),
    ("workbench", "Save"): (
        "Saves the current Workbench project to disk, optionally overwriting an existing file."
    ),
    ("workbench", "system1.GetContainer"): (
        "Accesses a component container (such as Geometry, Mesh, or Setup) inside a Workbench system."
    ),
    ("workbench", "setup1.Edit"): (
        "Opens the Setup component editor in interactive or headless batch mode."
    ),
    ("workbench", "setup1.Exit"): (
        "Closes the active Setup component session cleanly."
    ),
    ("workbench", "setup1.SendCommand"): (
        "Sends a native solver command string (for example Fluent TUI) to the Setup component."
    ),
    ("workbench", "template1.CreateSystem"): (
        "Creates a new Workbench system from a template, optionally sharing or linking upstream components."
    ),
}


def command_doc_url(command: dict) -> str:
    """Return the first official documentation URL from command sources, or empty string."""
    for source in command.get("sources") or ():
        if isinstance(source, dict):
            url = str(source.get("url") or "").strip()
            if url.startswith(("http://", "https://")):
                return url
    return ""


def command_summary_text(command: dict) -> str:
    """Return a concise, original plain-language summary for any catalog command."""
    extensions = command.get("extensions") or {}
    legacy = command.get("legacy") or {}
    for candidate in (
        command.get("description"),
        command.get("summary"),
        extensions.get("summary"),
        legacy.get("summary"),
    ):
        if isinstance(candidate, str) and candidate.strip():
            return candidate.strip()

    product = str(command.get("product_id") or "").strip().casefold()
    path = str(command.get("command_path") or "").strip()
    curated = _CURATED_SUMMARIES.get((product, path))
    if curated:
        return curated

    _flow_id, flow_label, _order, _stage_id, stage_label = classify_command_stage(command)
    context = flow_label.removesuffix(" Workflow").strip() or "Ansys"
    language = str(command.get("language") or "").strip().casefold()
    lang_label = _LANGUAGE_LABELS.get(language, language or "the command interface")
    if path:
        return f"{context} ({stage_label}): configures or executes '{path}' in {lang_label}."
    return f"{context} ({stage_label}): executes a command in {lang_label}."
