# ANSYS Journal Studio

An unofficial offline desktop editor and linter for ANSYS journals and scripts.
The Python core and CLI run without wxPython. The desktop interface uses wxPython
4.3.1 or newer.

## Install

```powershell
uv venv .venv --python 3.12
uv pip install -e ".[dev,gui]"
```

## Run

```powershell
ansys-journal-studio-gui
ansys-journal-studio path\to\journal.jou --format json
python -m ansys_journal_studio path\to\journal.jou
```

When no document is open, the welcome page provides file, project, template, and
recent-item actions. Open a journal, confirm its detected dialect, then run
**Lint Current** or **Lint Project**. Select a diagnostic to see its explanation,
fix, and documentation action. The command browser docks beside the project tree
and groups searchable commands by product, release, and category; double-click a
command or use **Insert command** to add it at the cursor. The template gallery
previews Fluent TUI and Scheme starters before opening a new tab.

The View menu toggles panes and restores the default layout. Preferences persist
language, system/light/dark theme, editor font size, lint-as-you-type, and debounce.
The editor supports Ctrl+= / Ctrl+- for font size, brace matching, line-specific
diagnostic markers, and hover messages. Reports can be copied or exported as JSON
or Markdown.

## Plugin payload

```powershell
python -m ansys_journal_studio.plugin_export --out .\payload
```

The payload retains the `org.hpcclient.ansyslint` trusted-tool identifier and
Plugin API v2 entry point. Its engine loads lazily and keeps the linter API used
by HPC Client GUI. It includes a lightweight host page adapter. The full editor
is available as the standalone wx application.

## Licence and affiliation

The project is MIT licensed. It is independent and unaffiliated with Ansys Inc.
or any of its affiliates. ANSYS is a product name owned by Ansys Inc.

## Screenshots

![ANSYS Journal Studio workbench](docs/screenshots/main-window.png)

![Welcome page](docs/screenshots/welcome.png)

![Searchable docked command browser](docs/screenshots/command-browser.png)

![Turkish interface](docs/screenshots/turkish-ui.png)
