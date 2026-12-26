# Changelog

## 0.3.0

- Added Fluent linter version-boundary rules for releases 24.2 through 26.1 and fixed the exported host panel in `wx_page.py`.
- Added standalone-app MAPDL literal lint and `SAVE`/`RESUME` serialization for evidenced filename and extension fields.
- Expanded the standalone application GUI through W01–W05, W14, and W16, including document lifecycle, command browser views, prompt editing, and catalog insertion workflows.
- The standalone application includes 7,211 command records, 5,786 documented records, 157 complete signatures, and 63 commands renderable from shipped defaults. Its evidence coverage includes 14 ANSYS products × 4 releases (24.2, 25.1, 25.2, and 26.1), plus PyAnsys API evidence.
- Real ANSYS execution was not performed: runtime status is `NOT_RUN`.

## 0.2.1

- Added the welcome page, dockable command tree, command help, and template preview gallery.
- Added diagnostic detail cards, severity-specific markers and hover messages, sortable results, and file badges.
- Added persisted editor preferences, pane controls, cursor/context/count status fields, and accessible toolbar labels.
- Added screenshot coverage for the welcome page, command browser, diagnostics, and Turkish UI.

## 0.2.0

- Consolidated the offline ANSYS linter into a standalone Python package.
- Added a wxPython editor, dockable project and diagnostics panes, and bilingual labels.
- Added Plugin API v2 payload export with hash and size metadata.
