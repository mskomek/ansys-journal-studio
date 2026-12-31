# Installation and Quick Start

You can use ANSYS Journal Studio as a **standalone Windows bundle**, a **Python package (`pip` / `uv`)**, or an **HPC Client GUI plugin**.

---

## Option 1: Standalone Windows Release (No Python Required)

For Windows desktop users who want a ready-to-run GUI without managing Python environments:

1. Open the repository's **Releases** page on GitHub.
2. Download the Windows standalone archive: `ansys-journal-studio-<version>-windows-x64.zip` and `SHA256SUMS.txt`.
3. *(Recommended)* Verify the archive checksum in PowerShell:
   ```powershell
   Get-FileHash .\ansys-journal-studio-v0.3.0-windows-x64.zip -Algorithm SHA256
   ```
   Compare the hash with the matching line in `SHA256SUMS.txt`.
4. Extract the `.zip` archive to a folder of your choice (e.g., `C:\Tools\ansys-journal-studio\`).
5. Launch `ansys-journal-studio.exe`.

> **Note:** The standalone bundle is built as a PyInstaller `--onedir --windowed` package containing Python, wxPython, all command catalog packs, templates, and locales. Keep `ansys-journal-studio.exe` together with its sibling `_internal/` folder.

---

## Option 2: Install via `pip` or `uv` (Wheel / Source)

Requires **Python 3.12 or newer**.

### Core + CLI only (Linux, macOS, Windows — zero third-party dependencies)

```powershell
pip install ansys-journal-studio
```

Or from a downloaded release wheel:

```powershell
pip install ansys_journal_studio-0.3.0-py3-none-any.whl
```

### Full Desktop GUI (Windows / platforms with wxPython >= 4.3.1)

```powershell
uv venv .venv --python 3.12
uv pip install -e ".[dev,gui]"
```

Or with standard `pip`:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install "ansys-journal-studio[gui]"
```

### Running from the Command Line

```powershell
# Launch the desktop workbench
ansys-journal-studio-gui

# Launch with a custom preferences profile
ansys-journal-studio-gui --profile path\to\studio.ini

# Run the offline CLI linter (text or JSON output)
ansys-journal-studio path\to\journal.jou
ansys-journal-studio path\to\journal.jou --format json
ansys-journal-studio path\to\journal.jou --command-checks
```

---

## Option 3: HPC Client GUI Plugin Manager (`org.hpcclient.ansyslint`)

If you already use **HPC Client GUI** (`>=1.5.0`) to submit batch jobs to SLURM/PBS clusters:

1. Open **HPC Client GUI** → **Plugins** → **Plugin Manager**.
2. Locate **ANSYS Journal Studio** (`org.hpcclient.ansyslint`) in the official registry and click **Install**.
3. Open the plugin panel to select local journal files and run offline pre-flight linting before uploading cases to your cluster.

See [[HPC Client GUI Integration|HPC-Client-GUI-Integration]] for details on the Trusted Tool security model and building custom plugin payloads.

---

## First-Launch Walkthrough

When you start `ansys-journal-studio-gui` with no open files, you are greeted by the **Welcome Page**:

1. **Open or Create a Journal**
   - Click **New Document** (`Ctrl+N`) for a blank editor tab, **Open File** for an existing `.jou`, `.mac`, `.wbjn`, `.cse`, or `.py` script, or **Template Gallery** to preview and start from one of the built-in 2025 R2 starter templates.
   - You can also open a folder as a **Project** to browse and batch-lint multiple scripts together.

2. **Confirm Dialect & Release Context**
   - The toolbar displays the detected **Product / Dialect** (e.g., `Fluent`, `MAPDL`, `Workbench`, `CFD-Post`) and target **ANSYS Release** (`24.2`, `25.1`, `25.2`, `26.1`).
   - Switching the product or release immediately synchronizes the **Command Browser** and linter version-boundary rules.

3. **Explore the Dockable Panes**
   - **Command Browser** (`View` → `Command Browser`): Browse commands by **Workflow**, **Command Tree**, or **A–Z**, filter by mode (`All`, `Meshing`, `Solution`), search with natural engineering terms, and click **Insert** or **Edit & Insert**.
   - **Diagnostics Pane**: Displays lint errors, warnings, and info findings with line numbers. Click any finding to jump to that line and view its explanation, suggested fix, and official documentation link.
   - **Adaptive 720p Layout**: On compact screens (`1280×720`), opening the Command Browser automatically hides an empty Project pane so the editor retains comfortable horizontal space.

4. **Lint & Export Reports**
   - Use **Lint Current** or **Lint Project** (or enable **Lint as you type** in Preferences with configurable debounce).
   - Hover over underlined lines in the editor to read diagnostic tooltips inline.
   - Export findings as **JSON** or **Markdown** from the report menu for code reviews or HPC job logs.

5. **Customize Preferences**
   - Adjust **Language** (English / Turkish), **Theme** (System / Light / Dark), **Editor Font Size** (`Ctrl+=` / `Ctrl+-`), and **View → Restore Default Layout** at any time.
