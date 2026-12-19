# W04 — Second-pass audit

- High: a path alone could produce a runnable command. Rendering now requires
  complete signature and field evidence.
- High: unknown or contextual defaults could be silently substituted.
  Only evidenced literal defaults are selected automatically.
- Medium: ambiguous quoting and unsupported types are rejected.
- Medium: synthetic fixtures do not establish ANSYS runtime behavior.
