# W05 — Second-pass audit

- High: unknown legacy paths must not be inserted as executable commands.
  They now require an explicit draft-comment action.
- High: mismatched document dialect or release blocks insertion.
- Medium: preview and insertion share the renderer; invalid input disables
  insertion. Native tests cover preview and undo.
- Medium: no licensed ANSYS execution has been verified.
