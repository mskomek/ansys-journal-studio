# W15 — Optional command checks

Status **PARTIAL**. Implementation `2e96cd2` adds opt-in CLI, GUI and programmatic
checks for source-backed simple Fluent lines. The existing lint API and default
behavior remain unchanged. Unknown scopes, complex expressions and conditional
graphs are skipped. Missing required values produce an advisory.

Full suite 127 passed; Ruff and diff checks passed. Synthetic tests cover source
gates, scope, coordinates and false-positive avoidance. No shipped record yet
qualifies for these checks. Other dialect checks remain open.
