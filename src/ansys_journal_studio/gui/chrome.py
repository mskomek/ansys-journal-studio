"""Localized toolbar and menu composition for the ANSYS workbench."""

from __future__ import annotations

import wx

from . import i18n
from .browser_views import PRODUCTS


def build_toolbar(frame):
    toolbar = frame.CreateToolBar(wx.TB_HORIZONTAL | wx.TB_FLAT)
    groups = ((('action.new', wx.ART_NEW, frame.new_document),
               ('action.open', wx.ART_FILE_OPEN, frame._open_file_dialog),
               ('action.open_folder', wx.ART_FOLDER_OPEN, frame._open_folder_dialog)),
              (('action.save', wx.ART_FILE_SAVE, frame.save_current),
               ('action.lint', wx.ART_TICK_MARK, frame.lint_current),
               ('action.lint_folder', wx.ART_EXECUTABLE_FILE, frame.lint_project)),
              (('action.new_template', wx.ART_REPORT_VIEW, frame.new_from_template),
               ('action.commands', wx.ART_LIST_VIEW, frame.command_browser)),
              (('action.export', wx.ART_FILE_SAVE_AS, frame.diagnostics.export_report),
               ('action.cancel', wx.ART_CROSS_MARK, frame.cancel_lint)))
    frame._tool_items = []
    frame._toolbar_buttons = []
    button_attrs = {
        "action.lint": "lint_button",
        "action.new_template": "template_button",
        "action.commands": "commands_button",
    }
    for group in groups:
        if frame._tool_items:
            toolbar.AddSeparator()
        for key, art, handler in group:
            label = i18n.text(key)
            if key in button_attrs:
                button_label = (
                    i18n.text("toolbar.lint")
                    if key == "action.lint"
                    else i18n.toolbar_label(key)
                )
                button = wx.Button(toolbar, label=button_label)
                button.SetToolTip(label)
                button.Bind(wx.EVT_BUTTON, lambda _event, callback=handler: callback())
                toolbar.AddControl(button)
                setattr(frame, button_attrs[key], button)
                frame._toolbar_buttons.append((button, key))
                continue
            bitmap = wx.ArtProvider.GetBitmap(art, wx.ART_TOOLBAR, frame.FromDIP(wx.Size(16, 16)))
            tool = toolbar.AddTool(wx.ID_ANY, label, bitmap, shortHelp=label)
            tool.SetLongHelp(label)
            ident = tool.GetId()
            frame.Bind(wx.EVT_TOOL, lambda event, callback=handler: callback(), id=ident)
            frame._tool_items.append((ident, key))
    toolbar.AddSeparator()
    frame.dialect_label = wx.StaticText(toolbar, label=i18n.text("label.dialect"))
    toolbar.AddControl(frame.dialect_label)
    frame.dialect_choice = wx.ComboBox(
        toolbar,
        choices=[i18n.text("choice.auto"), "fluent", "mapdl", "ccl", "workbench", "mechanical", "spaceclaim"],
        style=wx.CB_READONLY,
    )
    frame.dialect_choice.SetSelection(0)
    toolbar.AddControl(frame.dialect_choice)
    frame.version_label = wx.StaticText(toolbar, label=i18n.text("label.version"))
    toolbar.AddControl(frame.version_label)
    frame.version_choice = wx.ComboBox(
        toolbar, choices=["24.2", "25.1", "25.2", "26.1"], style=wx.CB_READONLY
    )
    frame.version_choice.SetStringSelection("25.2")
    toolbar.AddControl(frame.version_choice)
    frame.product_label = wx.StaticText(toolbar, label=i18n.text("label.product"))
    toolbar.AddControl(frame.product_label)
    frame.product_choice = wx.ComboBox(
        toolbar, choices=list(PRODUCTS), style=wx.CB_READONLY
    )
    frame.product_choice.SetSelection(0)
    toolbar.AddControl(frame.product_choice)
    toolbar.Realize()


def _add_item(frame, menu, key, callback, accelerator="", check=False):
    kind = wx.ITEM_CHECK if check else wx.ITEM_NORMAL
    label = i18n.text(key)
    ident = wx.NewIdRef()
    item = menu.Append(ident, label, kind=kind)
    if accelerator:
        item.SetItemLabel(f"{label}\t{accelerator}")
    frame.Bind(wx.EVT_MENU, lambda event: callback(), id=ident)
    return item


def build_menus(frame):
    bar = wx.MenuBar()
    file_menu = wx.Menu()
    _add_item(frame, file_menu, "action.new", frame.new_document, "Ctrl+N")
    _add_item(frame, file_menu, "action.open", frame._open_file_dialog, "Ctrl+O")
    _add_item(frame, file_menu, "action.open_folder", frame._open_folder_dialog)
    frame.recent_menu = wx.Menu()
    file_menu.AppendSubMenu(frame.recent_menu, i18n.text("menu.recent"))
    file_menu.AppendSeparator()
    _add_item(frame, file_menu, "action.new_template", frame.new_from_template)
    _add_item(frame, file_menu, "action.save", frame.save_current, "Ctrl+S")
    _add_item(frame, file_menu, "action.save_as", frame.save_as, "Ctrl+Shift+S")
    _add_item(frame, file_menu, "action.export", frame.diagnostics.export_report)
    _add_item(frame, file_menu, "action.exit", frame.Close)
    edit_menu = wx.Menu()
    _add_item(frame, edit_menu, "action.find", frame.find_text, "Ctrl+F")
    _add_item(frame, edit_menu, "action.replace", frame.replace_text, "Ctrl+H")
    _add_item(frame, edit_menu, "action.goto", frame.goto_line, "Ctrl+G")
    lint_menu = wx.Menu()
    _add_item(frame, lint_menu, "action.lint", frame.lint_current, "F6")
    _add_item(frame, lint_menu, "action.lint_folder", frame.lint_project, "Shift+F6")
    _add_item(frame, lint_menu, "action.commands", frame.command_browser)
    _add_item(frame, lint_menu, "action.auto_lint", frame.toggle_auto_lint, check=True)
    item = _add_item(frame, lint_menu, "action.command_checks", frame.toggle_command_checks, check=True)
    item.Check(frame._command_checks)
    frame.view_menu = wx.Menu()
    _add_item(frame, frame.view_menu, "action.lang_en", lambda: frame.set_language("en"))
    _add_item(frame, frame.view_menu, "action.lang_tr", lambda: frame.set_language("tr"))
    frame.view_menu.AppendSeparator()
    frame._pane_menu_items = {}
    for name, key in frame._view_panes:
        item = _add_item(frame, frame.view_menu, key,
                         lambda pane=name: frame.toggle_pane(pane), check=True)
        item.Check(frame._aui.GetPane(name).IsShown())
        frame._pane_menu_items[name] = item
    frame.view_menu.AppendSeparator()
    _add_item(frame, frame.view_menu, "action.reset_layout", frame.reset_layout)
    _add_item(frame, frame.view_menu, "action.preferences", frame.show_preferences)
    help_menu = wx.Menu()
    _add_item(frame, help_menu, "action.about", frame.show_about)
    for menu, key in ((file_menu, "menu.file"), (edit_menu, "menu.edit"),
                      (lint_menu, "menu.lint"), (frame.view_menu, "menu.view"),
                      (help_menu, "menu.help")):
        bar.Append(menu, i18n.text(key))
    frame.SetMenuBar(bar)
    frame._refresh_recent_menu()
