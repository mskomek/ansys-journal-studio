"""Filtered file tree with diagnostic badges and cancellable scanning."""

from __future__ import annotations

import os
import threading
from pathlib import Path

import wx

from . import i18n

SUPPORTED_SUFFIXES = {".jou", ".wbjn", ".py", ".dat", ".inp", ".mac", ".ccl",
                     ".pre", ".cse", ".tse", ".rpl", ".js", ".dfjnl"}


class ProjectTree(wx.Panel):
    def __init__(self, parent, on_open, on_status):
        super().__init__(parent)
        self._on_open = on_open
        self._on_status = on_status
        self.root_path: Path | None = None
        self._cancel = threading.Event()
        self._paths = {}
        self._items = {}
        self.show_all_files = False
        self.filter_toggle = wx.CheckBox(self, label=i18n.text("tree.show_all"))
        self.filter_toggle.Bind(wx.EVT_CHECKBOX, self._toggle_filter)
        self.tree = wx.TreeCtrl(self, style=wx.TR_HAS_BUTTONS | wx.TR_LINES_AT_ROOT)
        self.tree.SetName(i18n.text("access.project_tree"))
        self.tree.Bind(wx.EVT_TREE_ITEM_ACTIVATED, self._activate)
        self.tree.SetDropTarget(_FileDrop(self))
        self._images = wx.ImageList(self.FromDIP(16), self.FromDIP(16))
        self._icon = {}
        for key, art in (("folder", wx.ART_FOLDER), ("file", wx.ART_NORMAL_FILE),
                         ("error", wx.ART_ERROR), ("warning", wx.ART_WARNING),
                         ("info", wx.ART_INFORMATION)):
            bitmap = wx.ArtProvider.GetBitmap(art, wx.ART_OTHER,
                                              wx.Size(self.FromDIP(16), self.FromDIP(16)))
            self._icon[key] = self._images.Add(bitmap)
        self.tree.AssignImageList(self._images)
        layout = wx.BoxSizer(wx.VERTICAL)
        layout.Add(self.filter_toggle, 0, wx.EXPAND | wx.ALL, self.FromDIP(5))
        layout.Add(self.tree, 1, wx.EXPAND)
        self.SetSizer(layout)

    def scan(self, folder: str | Path):
        self.root_path = Path(folder).resolve()
        self._cancel.set()
        self._cancel = threading.Event()
        cancel = self._cancel
        base = self.root_path
        wx.CallAfter(self._on_status, i18n.text("status.scanning"))
        threading.Thread(target=self._scan_worker, args=(base, cancel), daemon=True,
                         name="ansys-tree-scan").start()

    def cancel(self):
        self._cancel.set()

    def _scan_worker(self, base: Path, cancel: threading.Event):
        paths = []
        for current, dirs, names in os.walk(base, followlinks=False):
            if cancel.is_set():
                return
            dirs[:] = [name for name in dirs if not name.startswith(".")
                       and name not in {".git", ".venv", "venv", "node_modules"}]
            for name in sorted(names):
                path = Path(current) / name
                if self.show_all_files or path.suffix.lower() in SUPPORTED_SUFFIXES:
                    paths.append(path)
                    if len(paths) >= 3000:
                        break
            if len(paths) >= 3000:
                break
        if not cancel.is_set():
            wx.CallAfter(self._populate, base, paths)

    def _populate(self, base: Path, paths):
        if base != self.root_path:
            return
        self.tree.DeleteAllItems()
        root = self.tree.AddRoot(base.name or str(base), self._icon["folder"])
        nodes = {(): root}
        self._paths = {}
        self._items = {}
        for path in paths:
            parts = path.relative_to(base).parts
            parent, walked = root, ()
            for index, part in enumerate(parts):
                walked += (part,)
                if walked not in nodes:
                    is_file = index == len(parts) - 1
                    image = self._icon["file"] if is_file else self._icon["folder"]
                    nodes[walked] = self.tree.AppendItem(parent, part, image)
                parent = nodes[walked]
            item_id = parent.GetID()
            self._paths[item_id] = path
            self._items[path.resolve()] = parent
        self.tree.Expand(root)
        self._on_status(i18n.text("tree.files_found").format(count=len(paths)))

    def set_diagnostics(self, diagnostics):
        if not self.root_path:
            return
        for path, item in self._items.items():
            self.tree.SetItemImage(item, self._icon["file"])
        priorities = {"info": 1, "warning": 2, "error": 3}
        by_path = {}
        for diagnostic in diagnostics:
            raw = getattr(diagnostic, "file_path", "")
            candidate = Path(raw) if raw else Path()
            if not candidate.is_absolute():
                candidate = self.root_path / candidate
            candidate = candidate.resolve()
            severity = getattr(getattr(diagnostic, "severity", "info"), "value",
                               getattr(diagnostic, "severity", "info"))
            if priorities.get(severity, 0) > priorities.get(by_path.get(candidate, ""), 0):
                by_path[candidate] = severity
        for path, severity in by_path.items():
            item = self._items.get(path)
            if item:
                self.tree.SetItemImage(item, self._icon.get(severity, self._icon["file"]))

    def set_language(self):
        self.filter_toggle.SetLabel(i18n.text("tree.show_all"))
        self.tree.SetName(i18n.text("access.project_tree"))

    def _toggle_filter(self, _event):
        self.show_all_files = self.filter_toggle.GetValue()
        if self.root_path:
            self.scan(self.root_path)

    def _activate(self, event):
        path = self._paths.get(event.GetItem().GetID())
        if path:
            self._on_open(path)


class _FileDrop(wx.FileDropTarget):
    def __init__(self, panel):
        super().__init__()
        self.panel = panel

    def OnDropFiles(self, _x, _y, filenames):
        for filename in filenames:
            path = Path(filename)
            self.panel.scan(path) if path.is_dir() else self.panel._on_open(path)
        return True
