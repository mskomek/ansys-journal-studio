"""wx application entry point."""

from __future__ import annotations

import sys

import wx

from .frame import AnsysFrame


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    app = wx.App(False)
    frame = AnsysFrame(initial_path=args[0] if args else None)
    frame.Show()
    app.SetTopWindow(frame)
    return app.MainLoop()
