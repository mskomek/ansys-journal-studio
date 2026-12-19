# W16 — Second-pass audit

- High: the former fixed cap hid records. Pagination and search cover the full
  catalog.
- Medium: delayed search could leave an old command selectable. The tree and
  insertion buttons are disabled until the new filter is applied.
- Medium: native allocations are absent from the Python memory measurement.
- Manual accessibility and DPI checks remain open.
