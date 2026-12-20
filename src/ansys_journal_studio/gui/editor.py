"""StyledTextCtrl editor, syntax colours, markers, hover help, and navigation."""

from __future__ import annotations

import wx
import wx.stc as stc

from . import i18n

MARKERS = {"error": 1, "warning": 2, "info": 3}
INDICATORS = {"error": 8, "warning": 9, "info": 10}


class JournalEditor(stc.StyledTextCtrl):
    def __init__(self, parent, on_change=None, on_cursor=None, on_font_size=None,
                 font_size=11, theme="system"):
        super().__init__(parent, style=wx.BORDER_NONE)
        self.SetName(i18n.text("access.editor"))
        self._on_change, self._on_cursor = on_change, on_cursor
        self._on_font_size = on_font_size
        self.font_size, self.theme = int(font_size), theme
        self._messages: dict[int, list[str]] = {}
        self.SetMarginType(0, stc.STC_MARGIN_NUMBER)
        self.SetMarginType(1, stc.STC_MARGIN_SYMBOL)
        self.SetMarginMask(1, sum(1 << marker for marker in MARKERS.values()))
        self.SetMarginWidth(1, self.FromDIP(16))
        self.SetTabWidth(4)
        self.SetUseTabs(False)
        self.SetCaretLineVisible(True)
        self.SetWrapMode(stc.STC_WRAP_NONE)
        self._configure_markers()
        self._configure_font()
        self.apply_theme(theme)
        self.Bind(stc.EVT_STC_CHANGE, self._changed)
        self.Bind(stc.EVT_STC_UPDATEUI, self._update_ui)
        self.Bind(stc.EVT_STC_DWELLSTART, self._dwell_start)
        self.Bind(stc.EVT_STC_DWELLEND, lambda _event: self.CallTipCancel())
        self.Bind(wx.EVT_KEY_DOWN, self._key_down)

    def _configure_markers(self):
        markers = (("error", stc.STC_MARK_CIRCLE),
                   ("warning", stc.STC_MARK_SHORTARROW),
                   ("info", stc.STC_MARK_SMALLRECT))
        for severity, shape in markers:
            self.MarkerDefine(MARKERS[severity], shape, wx.Colour(255, 255, 255),
                              _severity_colour(severity, self.theme))
            indicator = INDICATORS[severity]
            self.IndicatorSetStyle(indicator, stc.STC_INDIC_SQUIGGLE)
            self.IndicatorSetForeground(indicator, _severity_colour(severity, self.theme))

    def _configure_font(self):
        font = wx.Font(wx.FontInfo(self.font_size).Family(wx.FONTFAMILY_TELETYPE))
        self.StyleSetFont(stc.STC_STYLE_DEFAULT, font)
        self.StyleSetFont(stc.STC_STYLE_LINENUMBER, font)
        self.StyleClearAll()
        self._resize_line_margin()

    def _resize_line_margin(self):
        digits = max(2, len(str(max(1, self.GetLineCount()))))
        width = self.TextWidth(stc.STC_STYLE_LINENUMBER, "9" * digits)
        self.SetMarginWidth(0, width + self.FromDIP(12))

    def apply_theme(self, theme="system"):
        self.theme = theme
        if theme == "dark":
            background, foreground = wx.Colour(32, 34, 38), wx.Colour(230, 232, 236)
        elif theme == "light":
            background, foreground = wx.Colour(250, 250, 250), wx.Colour(32, 34, 38)
        else:
            background = wx.SystemSettings.GetColour(wx.SYS_COLOUR_WINDOW)
            foreground = wx.SystemSettings.GetColour(wx.SYS_COLOUR_WINDOWTEXT)
        self.StyleSetBackground(stc.STC_STYLE_DEFAULT, background)
        self.StyleSetForeground(stc.STC_STYLE_DEFAULT, foreground)
        self.SetCaretForeground(foreground)
        self.SetSelBackground(True, wx.SystemSettings.GetColour(wx.SYS_COLOUR_HIGHLIGHT))
        line = wx.Colour(48, 52, 58) if _is_dark(background) else wx.Colour(238, 241, 245)
        self.SetCaretLineBackground(line)
        self._configure_font()
        self._configure_markers()

    def set_font_size(self, size):
        self.font_size = max(8, min(28, int(size)))
        self._configure_font()
        if self._on_font_size:
            self._on_font_size(self.font_size)

    def configure_language(self, file_name: str, dialect: str = ""):
        suffix = file_name.lower().rsplit(".", 1)[-1] if "." in file_name else ""
        if suffix in {"py", "wbjn"} or dialect in {
            "mechanical", "spaceclaim", "sysc", "mechanical-python", "spaceclaim-python", "sysc-python"
        }:
            lexer, words = stc.STC_LEX_PYTHON, "from import def class if else for while return True False None"
            styles = {"comment": (stc.STC_P_COMMENTLINE, stc.STC_P_COMMENTBLOCK),
                      "keyword": (stc.STC_P_WORD,), "string": (stc.STC_P_STRING, stc.STC_P_STRINGEOL),
                      "number": (stc.STC_P_NUMBER,), "operator": (stc.STC_P_OPERATOR,)}
            bold = stc.STC_P_WORD
        elif suffix in {"jou", "scscript"} or dialect == "fluent":
            lexer = getattr(stc, "STC_LEX_LISP", stc.STC_LEX_NULL)
            words = "/file/read-case /file/set-tui-version /solve/iterate /exit"
            styles = {"comment": (stc.STC_LISP_COMMENT, stc.STC_LISP_MULTI_COMMENT),
                      "keyword": (stc.STC_LISP_KEYWORD, stc.STC_LISP_KEYWORD_KW),
                      "string": (stc.STC_LISP_STRING, stc.STC_LISP_STRINGEOL),
                      "number": (stc.STC_LISP_NUMBER,), "operator": (stc.STC_LISP_OPERATOR,)}
            bold = stc.STC_LISP_KEYWORD
        elif suffix in {"dat", "inp", "mac"} or dialect == "mapdl":
            lexer, words = getattr(stc, "STC_LEX_FORTRAN", stc.STC_LEX_NULL), "PREP7 SOLU POST1 FINISH ET NROPT SOLVE"
            styles = {"comment": (stc.STC_F_COMMENT,),
                      "keyword": (stc.STC_F_WORD, stc.STC_F_WORD2, stc.STC_F_WORD3),
                      "string": (stc.STC_F_STRING1, stc.STC_F_STRING2, stc.STC_F_STRINGEOL),
                      "number": (stc.STC_F_NUMBER,), "operator": (stc.STC_F_OPERATOR,)}
            bold = stc.STC_F_WORD
        elif suffix in {"ccl", "pre", "cse", "cst", "tse", "tst"} or dialect == "ccl":
            lexer, words = getattr(stc, "STC_LEX_XML", stc.STC_LEX_NULL), "FLOW: DOMAIN: BOUNDARY: SOLVER CONTROL: END"
            styles = {"comment": (stc.STC_H_COMMENT, stc.STC_H_XCCOMMENT),
                      "keyword": (stc.STC_H_TAG, stc.STC_H_ATTRIBUTE),
                      "string": (stc.STC_H_DOUBLESTRING, stc.STC_H_SINGLESTRING),
                      "number": (stc.STC_H_NUMBER,), "operator": (stc.STC_H_TAGEND,)}
            bold = stc.STC_H_TAG
        else:
            lexer, words, styles, bold = stc.STC_LEX_NULL, "", {}, None
        self.SetLexer(lexer)
        self.SetKeyWords(0, words)
        self.apply_theme(self.theme)
        dark = _is_dark(self.StyleGetBackground(stc.STC_STYLE_DEFAULT))
        palette = _syntax_palette(dark)
        for role, identifiers in styles.items():
            for identifier in identifiers:
                self.StyleSetForeground(identifier, palette[role])
        if bold is not None:
            self.StyleSetBold(bold, True)

    def clear_diagnostics(self):
        for severity in MARKERS:
            self.MarkerDeleteAll(MARKERS[severity])
            self.SetIndicatorCurrent(INDICATORS[severity])
            self.IndicatorClearRange(0, self.GetTextLength())
        self._messages.clear()

    def mark_diagnostic(self, line: int, start_column=1, end_column=None,
                        severity="error", message=""):
        line_index = max(0, int(line) - 1)
        severity = severity if severity in MARKERS else "info"
        self.MarkerAdd(line_index, MARKERS[severity])
        start = self.PositionFromLine(line_index) + max(0, int(start_column or 1) - 1)
        end = self.GetLineEndPosition(line_index) if end_column is None else (
            self.PositionFromLine(line_index) + int(end_column))
        self.SetIndicatorCurrent(INDICATORS[severity])
        self.IndicatorFillRange(start, max(1, end - start))
        if message:
            self._messages.setdefault(line_index, []).append(str(message))

    def goto_line(self, line: int):
        index = max(0, min(self.GetLineCount() - 1, int(line) - 1))
        self.GotoLine(index)
        self.SetFocus()

    def _changed(self, event):
        self._resize_line_margin()
        if self._on_change:
            self._on_change()
        event.Skip()

    def _update_ui(self, event):
        self._resize_line_margin()
        self._match_brace()
        if self._on_cursor:
            pos = self.GetCurrentPos()
            self._on_cursor(self.LineFromPosition(pos) + 1, self.GetColumn(pos) + 1)
        event.Skip()

    def _match_brace(self):
        position = self.GetCurrentPos()
        candidate = position if self.GetCharAt(position) in b"{}[]()" else position - 1
        if candidate < 0 or self.GetCharAt(candidate) not in b"{}[]()":
            self.BraceBadLight(-1)
            return
        match = self.BraceMatch(candidate)
        self.BraceHighlight(candidate, match) if match >= 0 else self.BraceBadLight(candidate)

    def _dwell_start(self, event):
        position = event.GetPosition()
        line = self.LineFromPosition(position)
        messages = self._messages.get(line, [])
        if messages:
            self.CallTipShow(position, "\n".join(messages))
        event.Skip()

    def _key_down(self, event):
        key = event.GetKeyCode()
        if event.ControlDown() and key in (ord("="), ord("+"), wx.WXK_ADD):
            self.set_font_size(self.font_size + 1)
        elif event.ControlDown() and key in (ord("-"), wx.WXK_SUBTRACT):
            self.set_font_size(self.font_size - 1)
        else:
            event.Skip()


def _is_dark(colour):
    return colour.Red() + colour.Green() + colour.Blue() < 384


def _severity_colour(severity, theme):
    dark = theme == "dark" or (theme == "system" and _is_dark(
        wx.SystemSettings.GetColour(wx.SYS_COLOUR_WINDOW)))
    colours = {"error": (255, 125, 120) if dark else (185, 40, 40),
               "warning": (255, 205, 100) if dark else (170, 110, 0),
               "info": (135, 185, 255) if dark else (35, 90, 175)}
    return wx.Colour(*colours[severity])


def _syntax_palette(dark):
    return {"comment": wx.Colour(145, 190, 150) if dark else wx.Colour(86, 125, 96),
            "keyword": wx.Colour(132, 175, 255) if dark else wx.Colour(40, 82, 168),
            "string": wx.Colour(255, 183, 115) if dark else wx.Colour(153, 82, 39),
            "number": wx.Colour(210, 160, 245) if dark else wx.Colour(126, 67, 152),
            "operator": wx.Colour(215, 215, 215) if dark else wx.Colour(75, 75, 75)}
