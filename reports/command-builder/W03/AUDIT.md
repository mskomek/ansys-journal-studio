# W03 — Second-pass audit

- High: v1 empty parameter lists could be mistaken for complete signatures.
  Migration marks them unknown and retains the full original row.
- High: corrupted or out-of-scope packs could load. The loader checks hash,
  scope and path containment.
- Medium: checkout line endings could invalidate hashes. The source is pinned
  to LF in Git attributes.
- Medium: runtime claims require runtime-level field evidence. Validation
  enforces this distinction.
