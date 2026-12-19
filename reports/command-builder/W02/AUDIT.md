# W02 — Second-pass audit

- Medium: selecting a group could retain stale details or enable insertion.
  The selection handler clears details and disables insertion.
- Medium: search expansion could overwrite the user's tree state. Search now
  keeps the normal expansion set and restores selection when cleared.
- Medium: the existing limit hid records. The count now exposes truncation;
  full discoverability remains W16 work.
