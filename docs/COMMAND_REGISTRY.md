# Command registry contract

The offline v2 contract lives in `core/commands`. Registry objects contain
`schema_version: 2` and a `commands` list. Unsupported versions fail validation.
Unknown command fields belong in `extensions`; `legacy` preserves the complete
original v1 row during migration.

## Records

- Identity consists of command ID, product, release, mode, language and path.
  IDs remain stable across migration. A path may identify a menu or an unknown
  entry. Only `kind: executable` can qualify for rendering.
- `parameter_status` distinguishes unknown, partial and complete signatures.
  An empty list with unknown status carries no claim about argument count.
- Parameters are ordered objects with name, type, required flag and default.
  Types include integer, decimal, enum, boolean, token, string, path, list,
  vector and expression. Enums carry choices. Constraints and units are
  metadata for validation and rendering.
- Default kinds are literal, runtime, context, suggested, required, unknown and
  none. Literal and suggested values carry an explicit value, including zero,
  false or an empty string. Other kinds have no value.
- Prompt nodes have unique IDs, parameter names, optional next and branch
  targets, and an optional repeat flag. Branch keys are serialized values.
  The graph starts at `prompt_start`, must be reachable and must be acyclic.
  Repetition describes a parameter's collection at one node.
- Sources carry source ID, HTTPS URL and release. Field evidence references a
  source ID, field, locator and documented or runtime level. A verified record
  requires evidence. A renderer must also check the specific fields it uses.
- Workflows, dependencies, preconditions and headless compatibility are retained
  as metadata. Unknown values carry no runtime guarantee.

## Migration and packs

`migrate_registry` preserves the full v1 row and ID. Legacy parameter labels
are retained in `legacy` and never promoted to typed defaults. The existing
linter catalogs and API remain independent. Their literal path overlap is
reported by `scripts/command_inventory.py`; overlap alone establishes no
signature or release parity.

`load_pack(product, release)` reads a package-local manifest, verifies the
source SHA-256 and scope, migrates legacy data when necessary, and validates the
result. Run `python scripts/build_command_manifest.py` after an intentional
change to the shipped v1 source. The source and manifests use LF for stable
checksums across checkouts. No network access is required.

The Fluent pack also supports a checksum-pinned reviewed overlay. It matches
the original command ID and path, retains the legacy record and records
field-level documentation evidence for classification and mode.
Documented tokens and choices in `extensions` remain research metadata.
They do not establish a complete prompt sequence or enable insertion.
Regenerate the manifest after reviewing an overlay change.

## Workflow definitions

A v2 registry may include a `workflow_packs` list. Each definition carries
`id`, `product_id`, `version_id`, `mode_scope`, `sources`, and `stages`.
Stages reference command IDs in the same scope and identify their source.
Optional edges and prerequisites reference stage IDs and source IDs.
Sources carry an HTTPS URL, matching release, evidence level, locator and
access date.
Loading rejects unknown commands, scope mismatches and cycles.
The browser receives these definitions with the catalog. Records without
verified membership appear under Unclassified. The shipped packs currently
have no verified workflow definitions.
