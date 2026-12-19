# W01 — Second-pass audit

- High: initial save assigned the path before writing. Fixed by assigning only
  after a successful write. Cancellation and failed-write tests pass.
- High: template tabs used synthetic disk paths. Replaced with pathless documents.
- Medium: delayed lint could target a closed tab. Guarded callback and stopped
  the timer on window close.
- Medium: a dirty synthetic smoke-test tab caused a modal prompt. Explicitly
  marked the test content saved; separate lifecycle tests cover cancellation.
