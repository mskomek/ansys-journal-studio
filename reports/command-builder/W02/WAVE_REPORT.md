# W02 — Command tree

Status **PASS** for context actions and tree state. Starting commit
`8295ae539a572ae8e28ad54dca75b3d35f9ed1d3`, implementation
`8f04d8d94b31b0b94e928c2dbbcf52a32b289b8d`.

Native wx tests cover clicked item selection, node-specific menu availability,
search restoration and persisted expansion state. Full suite 107 passed; Ruff
and diff checks passed. Insert with Edit is disabled pending W05.

The 5,000-record limit remains visible in the count and is scheduled for W16.
Mouse interaction was exercised through the native tree control and event
handlers in tests; a separate manual right-click session was not recorded.
