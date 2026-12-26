# SPDX-License-Identifier: MPL-2.0
"""Palette commune de coloration du script et des fiches de mots-clés."""

import re

from PySide6.QtGui import QColor, QFont, QFontDatabase, QSyntaxHighlighter, QTextCharFormat

from FaujaLang.imports import END, PRIVATE, PUBLIC, START, TREE, TREE_ROOT
from fauja.syntax_highlighting import SYNTAX_COLORS, syntax_spans


def syntax_formats():
    formats = {}
    for name, color in SYNTAX_COLORS.items():
        style = QTextCharFormat()
        style.setForeground(QColor(color))
        if name == "verb":
            style.setFontWeight(QFont.Weight.Bold)
        formats[name] = style
    return formats


def muted_syntax_formats(formats):
    muted = {}
    for name, original in formats.items():
        style = QTextCharFormat(original)
        color = original.foreground().color().toHsv()
        color.setHsv(color.hue(), round(color.saturation() * 0.55),
                     round(color.value() * 0.8))
        style.setForeground(color)
        muted[name] = style
    return muted


class FaujaHighlighter(QSyntaxHighlighter):
    def __init__(self, document):
        super().__init__(document)
        self.formats = syntax_formats()
        self.muted_formats = muted_syntax_formats(self.formats)

    def highlightBlock(self, text):
        if text.startswith(START):
            self.setCurrentBlockState(1)
            self._hide_import_marker(text)
            return
        if self.previousBlockState() == 1:
            self.setCurrentBlockState(0 if text == END else 1)
            if text == END:
                self._hide_import_marker(text)
                return
            prefix = next((part for part in (PRIVATE, PUBLIC, TREE_ROOT, TREE)
                           if text.startswith(part)), None)
            if prefix is not None:
                self._hide_import_marker(prefix)
                self._syntax_line(text[len(prefix):], len(prefix),
                                  protected=prefix in (PRIVATE, TREE_ROOT))
                return
            self._syntax_line(text, 0, protected=True)
            return
        self._syntax_line(text, 0)

    def _syntax_line(self, text, offset, *, protected=False):
        formats = self.muted_formats if protected else self.formats
        if protected:
            base = QTextCharFormat()
            base.setForeground(QColor("#9aadb9"))
            self.setFormat(offset, len(text), base)
        for name, start, end in syntax_spans(text):
            self.setFormat(offset + start, end - start, formats[name])

    def _hide_import_marker(self, text):
        style = QTextCharFormat()
        style.setForeground(QColor("#10283a"))
        style.setBackground(QColor("#10283a"))
        style.setFontPointSize(1)
        self.setFormat(0, len(text), style)


EXAMPLES_HEADING = "Exemples de syntaxe"


class KeywordDetailsHighlighter(QSyntaxHighlighter):
    """Applique aux fiches les couleurs des verbes, attributs et valeurs du script."""

    def __init__(self, document, *, code_font_family=None, texts=None):
        super().__init__(document)
        self.formats = syntax_formats()
        self.texts = texts
        self.code_format = QTextCharFormat()
        fixed_font = QFontDatabase.systemFont(QFontDatabase.SystemFont.FixedFont)
        family = code_font_family or fixed_font.family()
        self.code_format.setFontFamilies([family])
        self.code_formats = {name: QTextCharFormat(style) for name, style in self.formats.items()}
        for style in self.code_formats.values():
            style.setFontFamilies([family])

    def highlightBlock(self, text):
        label = self.texts.help if self.texts else str
        if text == label(EXAMPLES_HEADING):
            self.setCurrentBlockState(1)
            self.setFormat(0, len(text), self.formats["verb"])
            return
        if self.previousBlockState() == 1:
            self.setCurrentBlockState(1)
            self.setFormat(0, len(text), self.code_format)
            for kind, start, end in syntax_spans(text):
                self.setFormat(start, end - start, self.code_formats[kind])
            return
        self.setCurrentBlockState(0)
        if self.currentBlock().blockNumber() == 0:
            if not re.fullmatch(r"\.?[^\W\d]\w*(?:\.[^\W\d]\w*)*", text):
                return
            kind = "attribute" if text.startswith(".") else "verb"
            self.setFormat(0, len(text), self.formats[kind])
            return
        if text.startswith(label("Alias : ")):
            first = self.document().firstBlock().text()
            kind = "attribute" if first.startswith(".") else "verb"
            self.setFormat(len(label("Alias : ")), len(text) - len(label("Alias : ")), self.formats[kind])
        if text.startswith(label("Verbe : ")):
            self.setFormat(len(label("Verbe : ")), len(text) - len(label("Verbe : ")), self.formats["verb"])
        value_marker = label("Valeurs possibles : ")
        if value_marker in text:
            start = text.index(value_marker) + len(value_marker)
            self.setFormat(start, len(text) - start, self.formats["string"])
        elif text.startswith(label("Valeurs : ")):
            start = len(label("Valeurs : "))
            self.setFormat(start, len(text) - start, self.formats["string"])
        for match in re.finditer(r"\.[^\W\d]\w*", text):
            self.setFormat(match.start(), len(match.group()), self.formats["attribute"])
        for match in re.finditer(r'''("(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*')''', text):
            self.setFormat(match.start(), len(match.group()), self.formats["string"])
