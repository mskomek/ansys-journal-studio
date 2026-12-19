"""Capture reviewed workbench, welcome, command, and Turkish GUI states."""

from __future__ import annotations

import sys
from pathlib import Path

import wx

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))



def _window_bitmap(frame):
    """Render the frame itself, never the screen behind or on top of it.

    Copying from the screen would record whatever other window happens to cover
    the frame (browser tabs, chats), which must never end up in published docs.
    On Windows PrintWindow asks the window to paint itself into our bitmap.
    """
    if sys.platform != "win32":
        raise SystemExit("Screenshot capture is supported on Windows only.")
    import ctypes
    from ctypes import wintypes

    user32 = ctypes.windll.user32
    user32.PrintWindow.argtypes = [wintypes.HWND, wintypes.HDC, wintypes.UINT]
    user32.GetWindowRect.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.RECT)]
    hwnd = frame.GetHandle()
    rect = wintypes.RECT()
    user32.GetWindowRect(hwnd, ctypes.byref(rect))
    width, height = rect.right - rect.left, rect.bottom - rect.top
    bitmap = wx.Bitmap(width, height)
    memory = wx.MemoryDC(bitmap)
    pw_renderfullcontent = 0x00000002
    if not user32.PrintWindow(hwnd, memory.GetHandle(), pw_renderfullcontent):
        memory.SelectObject(wx.NullBitmap)
        raise SystemExit("PrintWindow failed; screenshot not written.")
    memory.SelectObject(wx.NullBitmap)
    # Windows 10/11 frames carry invisible resize borders on the left, right and bottom.
    border = max(0, (frame.GetSize().width - frame.GetClientSize().width) // 2)
    return bitmap.GetSubBitmap(wx.Rect(border, 0, width - 2 * border, height - border))

def capture(app, frame, name, diagnostic=None):
    _settle(app, frame)
    if diagnostic is not None:
        frame.details.show_diagnostic(diagnostic)
        for control in frame.details.card.GetChildren():
            control.Refresh()
            control.Update()
        wx.YieldIfNeeded()
    _window_bitmap(frame).SaveFile(
        str(ROOT / "docs" / "screenshots" / name), wx.BITMAP_TYPE_PNG)


def _settle(app, frame):
    frame.Layout()
    frame._aui.Update()
    frame.Show()
    if frame.IsIconized():
        frame.Iconize(False)
    frame.Raise()
    frame.SetFocus()
    if sys.platform == "win32":
        import ctypes

        handle = int(frame.GetHandle())
        ctypes.windll.user32.ShowWindow(handle, 9)
        ctypes.windll.user32.BringWindowToTop(handle)
        ctypes.windll.user32.SetForegroundWindow(handle)
    for _ in range(15):
        app.ProcessPendingEvents()
        wx.YieldIfNeeded()
        wx.MilliSleep(60)
    for window in (frame, frame.center, frame.notebook, frame.project_tree,
                   frame.diagnostics, frame.details, frame.GetToolBar()):
        if window:
            window.Refresh()
            window.Update()


def main() -> int:
    from ansys_journal_studio.gui.frame import AnsysFrame

    app = wx.App(False)
    fixture = ROOT / "tests" / "fixtures" / "fluent_missing_version.jou"
    project_folder = ROOT / "tests" / "fixtures"
    frame = AnsysFrame(initial_path=project_folder)
    frame.Show()
    frame.reset_layout()
    frame.set_language("en")
    frame.toggle_pane("commands", False)
    frame.toggle_pane("details", True)
    frame.toggle_pane("diagnostics", True)
    frame.toggle_pane("project", True)
    _settle(app, frame)
    frame.open_file(fixture)
    diagnostics = frame.run_lint_sync()
    if diagnostics:
        frame.diagnostics.list.SetItemState(0, wx.LIST_STATE_SELECTED, wx.LIST_STATE_SELECTED)
        frame._on_diagnostic(diagnostics[0])
    capture(app, frame, "main-window.png", diagnostics[0] if diagnostics else None)

    frame.toggle_pane("project", False)
    frame.toggle_pane("details", False)
    frame.toggle_pane("diagnostics", False)
    frame.command_browser()
    for _ in range(80):
        app.ProcessPendingEvents()
        wx.YieldIfNeeded()
        if frame.command_pane.tree.GetCount() > 4:
            break
        wx.MilliSleep(50)
    root = frame.command_pane.tree.GetRootItem()
    def first_command(parent):
        child, cookie = frame.command_pane.tree.GetFirstChild(parent)
        while child.IsOk():
            data = frame.command_pane.tree.GetItemData(child)
            if isinstance(data, dict) and "command_path" in data:
                return child
            nested = first_command(child)
            if nested.IsOk():
                return nested
            child, cookie = frame.command_pane.tree.GetNextChild(parent, cookie)
        return wx.TreeItemId()
    selected = first_command(root)
    if selected.IsOk():
        frame.command_pane.tree.SelectItem(selected)
    capture(app, frame, "command-browser.png")

    while frame.notebook.GetPageCount():
        frame.notebook.DeletePage(0)
    frame._sync_center()
    frame.toggle_pane("commands", False)
    frame.toggle_pane("project", True)
    frame.toggle_pane("diagnostics", False)
    frame.toggle_pane("details", False)
    capture(app, frame, "welcome.png")

    frame.set_language("en")
    frame.open_file(fixture)
    frame.set_language("tr")
    frame.toggle_pane("details", True)
    frame.toggle_pane("diagnostics", True)
    frame.toggle_pane("project", True)
    frame.toggle_pane("commands", False)
    diagnostics = frame.run_lint_sync()
    if diagnostics:
        frame.diagnostics.list.SetItemState(0, wx.LIST_STATE_SELECTED, wx.LIST_STATE_SELECTED)
        frame._on_diagnostic(diagnostics[0])
    capture(app, frame, "turkish-ui.png", diagnostics[0] if diagnostics else None)
    frame.Close()
    app.Yield()
    for path in sorted((ROOT / "docs" / "screenshots").glob("*.png")):
        print(path.relative_to(ROOT).as_posix())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
