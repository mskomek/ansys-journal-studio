# Contributing

Use Python 3.12 or newer. Install the development and GUI extras with
`uv pip install -e ".[dev,gui]"`. Run `ruff check .` and `pytest -q` before
submitting a change. Keep the core independent from wxPython and network access.
Keep source files below 400 lines when practical and split code by responsibility.

Please include tests for behavior changes. Do not add Ansys logos or copy
official help content marked `LINK_ONLY` in the research archive.
