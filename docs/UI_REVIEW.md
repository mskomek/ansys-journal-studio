# UI review

The existing host wx view presents file and folder selection, a lint action, a
results table, and a details area. That layout works for checking selected files
but leaves editing in another screen. It has no persistent project tree,
tabbed source editor, dialect syntax colors, inline diagnostic markers, or
searchable command browser. Product and version context is limited, and layout
state is not a central part of the workflow.

The standalone UI adds a dockable project tree, tabbed StyledTextCtrl editor,
diagnostics pane, rule detail card, command browser, template gallery, dialect and
version selectors, report export, language switching, and saved pane layout.
Folder enumeration, command catalog loading, and lint work run on workers.

## Reviewer follow-up

The latest review focused on selection context and long-session usability. Error,
warning, and info marks now have separate shapes and squiggle colours, and hover
text is retained per source line. Rule Details starts with a file summary and
becomes a structured diagnostic card on selection. The command browser docks
beside the project tree and groups entries by product, release, and category;
the template gallery provides a preview.

The toolbar no longer carries a progress gauge. Four status fields show task
progress, dialect/release, cursor location, and severity totals. Diagnostics are
sortable and retain resized columns. The welcome page, show-all file filter,
severity badges, pane toggles, reset-layout command, and persisted preferences
cover common start and review flows. Light, dark, and system editor colours remain
legible, while font size, lint debounce, and language are configurable.
