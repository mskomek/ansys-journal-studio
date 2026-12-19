# Decisions

- wxPython is an optional `gui` extra. The core and CLI remain usable without wx.
- The trusted payload retains `org.hpcclient.ansyslint`, Plugin API v2, and the
  `engine/ansys_lint/__init__.py` entry point. The linter API remains available
  through the package facade.
- The command registry and three templates are retained from revision `744d1bb`.
  The old Qt page is dropped and replaced by the standalone wx interface.
- Official Ansys help pages and PDF books marked `LINK_ONLY` remain links only.
