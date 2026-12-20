# W07 inline example audit

**PARTIAL**. Luna reviewed the implementation and source evidence a second time.

- `eac8026` limits insertion to three official inline examples. Values are explicit;
  no native prompt ordering, defaults or runtime verification is asserted. The GUI
  opens a review dialog for partial examples and displays the evidence limitation.
- `5a97ea5` preserves unknown global mode for the shared file command. Workflow
  membership requires an explicit source-backed stage entry and matching product
  and release. Tests reject missing evidence and mismatched scope.
- `9405412` keeps inline examples separate from complete default-renderable counts.
- Native Windows 260 tests passed. Ruff and diff passed. Full runtime prompts,
  conditional branches and most of the Fluent inventory remain unresolved.
  Local Fluent installation and license authorization were not verified, so no
  runtime session was launched.
