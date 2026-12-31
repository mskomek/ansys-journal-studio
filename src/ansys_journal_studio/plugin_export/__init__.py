"""Build the hash-pinned HPC Client GUI trusted-tool payload."""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
from pathlib import Path

PACKAGE_ROOT = Path(__file__).resolve().parents[1]
ENGINE_SOURCE = PACKAGE_ROOT / "core" / "ansys_lint"
CHANGELOG = """# Changelog

## 0.4.0

- Added 0-Unclassified numbered top-to-bottom workflow stages across all 7,211 commands and 14 ANSYS products (`24.2`–`26.1` release baseline support).
- Added smart description-aware and separator/camelCase command search, stock editable `ComboBox` + custom argument support in `CommandEditDialog`, curated command summaries with official documentation links, and 4 annotated example journals.

## 0.3.0

- Added Fluent linter version-boundary rules for releases 24.2 through 26.1 and fixed the exported host panel in `wx_page.py`.
- Added standalone-app MAPDL literal lint and `SAVE`/`RESUME` serialization for evidenced filename and extension fields.
- Expanded the standalone application GUI through W01–W05, W14, and W16.
- The standalone application includes 7,211 command records, 5,786 documented records, 157 complete signatures, and 63 commands renderable from shipped defaults. Its evidence coverage includes 14 ANSYS products × 4 releases (24.2, 25.1, 25.2, and 26.1), plus PyAnsys API evidence.
- Real ANSYS execution was not performed: runtime status is `NOT_RUN`.

## 0.2.0

- Consolidated the offline ANSYS linter as a standalone Python package.
- Added the wxPython editor, dockable project and diagnostics panes, bilingual labels, and Plugin API v2 payload export.
"""


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(65536), b""):
            digest.update(block)
    return digest.hexdigest()


def write_json(path: Path, value) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def _host_adapter() -> str:
    return '''"""Small lazy wx panel for the HPC Client GUI host."""

from __future__ import annotations


def build_page(parent=None, initial_paths=None):
    import wx

    from .api import lint_paths
    from .model import LintOptions

    panel = wx.Panel(parent)
    paths = list(initial_paths or [])
    output = wx.TextCtrl(panel, style=wx.TE_MULTILINE | wx.TE_READONLY)
    choose = wx.Button(panel, label="Open journals")
    lint_button = wx.Button(panel, label="Lint selected files")
    buttons = wx.BoxSizer(wx.HORIZONTAL)
    buttons.Add(choose, 0, wx.RIGHT, panel.FromDIP(8))
    buttons.Add(lint_button)
    layout = wx.BoxSizer(wx.VERTICAL)
    layout.Add(buttons, 0, wx.ALL, panel.FromDIP(8))
    layout.Add(output, 1, wx.EXPAND | wx.LEFT | wx.RIGHT | wx.BOTTOM, panel.FromDIP(8))
    panel.SetSizer(layout)

    def open_files(_event):
        dialog = wx.FileDialog(panel, "Select ANSYS journals", wildcard="All files|*.*",
                               style=wx.FD_OPEN | wx.FD_FILE_MUST_EXIST | wx.FD_MULTIPLE)
        if dialog.ShowModal() == wx.ID_OK:
            paths[:] = dialog.GetPaths()
        dialog.Destroy()

    def lint_files(_event):
        if not paths:
            output.SetValue("Select one or more local files first.")
            return
        result = lint_paths(paths, LintOptions())
        rows = []
        for file_result in result.files:
            for diagnostic in file_result.sorted_diagnostics():
                rows.append(f"{file_result.file_path}:{diagnostic.line}: "
                            f"{diagnostic.severity.value} {diagnostic.code} {diagnostic.message}")
        output.SetValue("\\n".join(rows) if rows else "No findings.")

    choose.Bind(wx.EVT_BUTTON, open_files)
    lint_button.Bind(wx.EVT_BUTTON, lint_files)
    return panel
'''


def export_payload(output: str | Path) -> Path:
    target = Path(output).resolve()
    if target.exists() and any(target.iterdir()):
        raise FileExistsError(f"output directory must be empty: {target}")
    target.mkdir(parents=True, exist_ok=True)
    engine = target / "engine" / "ansys_lint"
    shutil.copytree(ENGINE_SOURCE, engine, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    (engine / "wx_page.py").write_text(_host_adapter(), encoding="utf-8")
    readme = """# ANSYS Journal Studio plugin\n\nThis Plugin API v2 payload keeps the application-approved `org.hpcclient.ansyslint` identifier and the `engine/ansys_lint/__init__.py` loader contract. It runs the offline ANSYS linter and exposes a lightweight host panel.\n\nThe full standalone wxPython workbench is distributed from the ANSYS Journal Studio application package. This unofficial project is not affiliated with Ansys Inc.\n"""
    (target / "README.md").write_text(readme, encoding="utf-8")
    (target / "CHANGELOG.md").write_text(CHANGELOG, encoding="utf-8")
    entries = []
    for path in sorted(item for item in target.rglob("*") if item.is_file()):
        relative = path.relative_to(target).as_posix()
        if relative == "manifest.json":
            continue
        role = "documentation" if relative.endswith(".md") else (
            "linter-data" if relative.endswith(".json") else "linter-engine"
        )
        entries.append({"path": relative, "sha256": sha256(path), "size": path.stat().st_size, "role": role})
    manifest = {
        "schema_version": 1,
        "plugin_api": 2,
        "id": "org.hpcclient.ansyslint",
        "name": "ANSYS Journal Studio",
        "version": "0.4.0",
        "publisher": "HPC Client GUI",
        "license": "MIT",
        "description": "Unofficial offline ANSYS journal and script linting with a wx host panel.",
        "requires_app": ">=1.5.0",
        "capabilities": ["linter-tool"],
        "entrypoints": {"linter_engine": "engine/ansys_lint/__init__.py"},
        "files": entries,
    }
    write_json(target / "manifest.json", manifest)
    return target


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Export the ANSYS Journal Studio HPC GUI plugin payload")
    parser.add_argument("--out", required=True, help="empty output directory for the payload")
    args = parser.parse_args(argv)
    result = export_payload(args.out)
    print(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
