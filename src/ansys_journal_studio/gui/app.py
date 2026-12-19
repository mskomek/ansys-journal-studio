"""wx application entry point."""

from __future__ import annotations

import argparse
import sys

import wx

from .frame import AnsysFrame


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="ANSYS Journal Studio")
    parser.add_argument("path", nargs="?")
    parser.add_argument("--profile", help="Use a local configuration file")
    args = parser.parse_args(sys.argv[1:] if argv is None else argv)
    app = wx.App(False)
    config = (wx.FileConfig("AnsysJournalStudio", "Studio", args.profile, "",
                            wx.CONFIG_USE_LOCAL_FILE) if args.profile else None)
    frame = AnsysFrame(initial_path=args.path, config=config)
    frame.Show()
    app.SetTopWindow(frame)
    return app.MainLoop()
