# SPDX-License-Identifier: MPL-2.0
"""Dialogues FAUJA composés avec les surfaces approuvées du catalogue FHUD."""

from FaujaLang.languages import localized
from .language import preferred_name
from .i18n import tr, for_widget
from pathlib import Path
import re
from shiboken6 import delete

from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QFont
from PySide6.QtWidgets import (QApplication, QComboBox, QDialog, QFileDialog, QHBoxLayout, QLabel,
                               QPlainTextEdit, QScrollArea, QVBoxLayout, QWidget)

from fhud.ui import apply_theme, create_widget
from fhud.ui.theme import load_theme

from .syntax import FaujaHighlighter


MODAL_THEME = load_theme("cyberflux_ilots")


def keyword_explanations_for_source(catalog, source: str, *, texts=None) -> list[tuple[str, str]]:
    """Décrit les instructions reconnues dans un script, dans leur ordre d'apparition."""
    def explain(definition, fallback, prefix=""):
        if texts is None:
            return prefix + definition.canonical, definition.summary or fallback
        word = preferred_name(definition, texts.language) or definition.canonical
        summary = localized(definition.localized_summaries, texts.language, definition.summary)
        return prefix + word, summary or fallback

    explanations = []
    seen = set()
    verb = None
    parents = []
    for raw in source.splitlines():
        match = re.match(r"^([ \t]*)(\.?[^\W\d][\w.]*):", raw)
        if match is None:
            continue
        depth = len(match.group(1).expandtabs(4))
        name = match.group(2)
        if depth == 0 and not name.startswith("."):
            verb = catalog.resolve_verb(name)
            parents.clear()
            if verb and (verb.canonical, ()) not in seen:
                fallback = texts.help("Commande FAUJA") if texts else "Commande FAUJA"
                explanations.append(explain(verb, fallback))
                seen.add((verb.canonical, ()))
            continue
        if not verb or not name.startswith("."):
            continue
        while parents and parents[-1][0] >= depth:
            parents.pop()
        parent_path = tuple(parent_name for _, parent_name in parents)
        attribute = catalog.resolve_attribute(verb, parent_path, name[1:])
        if attribute is None:
            continue
        path = (*parent_path, attribute.canonical)
        if (verb.canonical, path) not in seen:
            fallback = (texts.help("Champ de {}", preferred_name(verb, texts.language) or verb.canonical)
                        if texts else f"Champ de {verb.canonical}")
            explanations.append(explain(attribute, fallback, "."))
            seen.add((verb.canonical, path))
        parents.append((depth, attribute.canonical))
    return explanations


def keyword_explanations_for_template(verb, catalog, source: str, *, texts=None) -> list[tuple[str, str]]:
    """Décrit le verbe et les attributs présents dans son gabarit."""
    return keyword_explanations_for_source(catalog, source, texts=texts)


def create_preview_dialog(parent, title: str, message: str, content: str, *, name: str,
                          notes: list[tuple[str, str]], note_name: str,
                          right_title: str = "Mots-clés utilisés"):
    dialog = create_widget("dialog_separated", {
        "title": title,
        "message": message,
        "details": "",
        "buttons": [{"id": "close", "text": tr(parent, "Fermer"), "role": "reject"}],
    }, parent)
    dialog.setWindowTitle(title)
    dialog.setProperty("fhudTransparentWindow", True)
    dialog.setProperty("fhudPreview", True)
    dialog.resize(1120, 560)
    dialog.setMinimumSize(800, 430)
    splitter = create_widget("splitter_rail", {
        "orientation": "horizontal", "panes": [],
    }, dialog)
    splitter.setObjectName("preview_splitter")
    code_panel = QWidget(splitter)
    code_layout = QVBoxLayout(code_panel)
    code_layout.setContentsMargins(0, 0, 0, 0)
    code_layout.setSpacing(8)
    code_heading = create_widget("label", {"text": tr(parent, "Code FAUJA")}, code_panel)
    code_heading.setObjectName("code_panel_title")
    code_layout.addWidget(code_heading)
    preview = create_widget("text_edit", {"text": content, "read_only": True}, code_panel)
    preview.setObjectName(name)
    preview.setLineWrapMode(QPlainTextEdit.LineWrapMode.NoWrap)
    code_layout.addWidget(preview)
    splitter.addWidget(code_panel)

    documentation_panel = QWidget(splitter)
    documentation_layout = QVBoxLayout(documentation_panel)
    documentation_layout.setContentsMargins(0, 0, 0, 0)
    documentation_layout.setSpacing(8)
    texts = for_widget(parent)
    heading = (texts.help(right_title) if texts and right_title == "Mots-clés utilisés"
               else tr(parent, right_title))
    documentation_heading = create_widget("label", {"text": heading}, documentation_panel)
    documentation_heading.setObjectName("keyword_panel_title")
    documentation_layout.addWidget(documentation_heading)
    documentation = QScrollArea(documentation_panel)
    documentation.setObjectName(note_name)
    documentation.setWidgetResizable(False)
    documentation.setFrameShape(QScrollArea.Shape.NoFrame)
    documentation_body = QWidget()
    documentation_body.setObjectName("documentation_body")
    entries = QVBoxLayout(documentation_body)
    entries.setContentsMargins(14, 14, 14, 14)
    entries.setSpacing(12)
    for term, description in notes:
        row = QWidget(documentation_body)
        row.setObjectName("documentation_row")
        row_layout = QHBoxLayout(row)
        row_layout.setContentsMargins(0, 0, 0, 0)
        row_layout.setSpacing(12)
        keyword = QLabel(f"{term}:", row)
        keyword.setObjectName("keyword_term")
        definition = QLabel(description, row)
        definition.setObjectName("keyword_description")
        for label in (keyword, definition):
            label.setWordWrap(False)
            row_layout.addWidget(label)
        row_layout.addStretch()
        entries.addWidget(row)
    if not notes:
        key = "Aucune instruction du catalogue reconnue dans ce script."
        empty = QLabel(texts.help(key) if texts else key, documentation_body)
        empty.setObjectName("documentation_empty")
        entries.addWidget(empty)
    entries.addStretch()
    documentation_body.adjustSize()
    documentation.setWidget(documentation_body)
    documentation_layout.addWidget(documentation)
    splitter.addWidget(documentation_panel)
    dialog.body.insertWidget(7, splitter)
    dialog.body.takeAt(8)
    dialog.body.insertSpacing(8, 14)
    dialog.body.setStretchFactor(splitter, 1)
    apply_theme(dialog, MODAL_THEME)
    splitter.setSizes([390, 650])
    dialog.code_highlighter = FaujaHighlighter(preview.document())
    font = QFont("Consolas")
    font.setPixelSize(15)
    preview.setFont(font)
    preview.setStyleSheet(
        f"background:{MODAL_THEME.panel}; color:{MODAL_THEME.foreground};"
        f"border:1px solid {MODAL_THEME.border_color}; padding:10px;"
    )
    documentation.setStyleSheet(
        f"background:{MODAL_THEME.panel}; border:1px solid {MODAL_THEME.border_color};"
    )
    documentation_body.setStyleSheet("background:transparent;")
    for label in documentation_body.findChildren(QLabel):
        label_font = QFont(MODAL_THEME.font_family)
        label_font.setPixelSize(14)
        label_font.setBold(label.objectName() == "keyword_term")
        label.setFont(label_font)
        label.setStyleSheet(
            f"color:{MODAL_THEME.accent if label.objectName() == 'keyword_term' else MODAL_THEME.foreground};"
            "background:transparent; border:0;"
        )
    documentation_body.adjustSize()
    dialog.code_highlighter.rehighlight()
    for heading in (splitter.widget(0).findChild(QWidget, "code_panel_title"),
                    splitter.widget(1).findChild(QWidget, "keyword_panel_title")):
        font = QFont(MODAL_THEME.font_family)
        font.setPixelSize(15)
        font.setBold(True)
        heading.setFont(font)
        heading.setStyleSheet(f"color:{MODAL_THEME.accent}; background:transparent;")
    dialog.title_label.setStyleSheet(
        f"color:{MODAL_THEME.foreground}; font-family:'{MODAL_THEME.font_family}';"
        "font-size:19px; font-weight:700; background:transparent;"
    )
    dialog.title_label.setWordWrap(True)
    dialog.message_label.setStyleSheet(
        f"color:{MODAL_THEME.muted}; font-family:'{MODAL_THEME.font_family}';"
        "font-size:14px; background:transparent;"
    )
    return dialog


def ask_unsaved_changes(parent, name: str) -> str:
    dialog = create_widget("dialog_separated", {
        "title": tr(parent, "MODIFICATIONS NON ENREGISTRÉES"),
        "message": tr(parent, 'Enregistrer {} avant de fermer ?', name),
        "details": "",
        "buttons": [
            {"id": "cancel", "text": tr(parent, "Annuler"), "role": "reject"},
            {"id": "discard", "text": tr(parent, "Ignorer"), "role": "accept"},
            {"id": "save", "text": tr(parent, "Enregistrer"), "role": "accept", "primary": True},
        ],
    }, parent)
    dialog.setProperty("fhudTransparentWindow", True)
    dialog.setProperty("fhudPreview", True)
    dialog.setWindowTitle(tr(parent, "Modifications non enregistrées"))
    apply_theme(dialog, MODAL_THEME)
    choice = []
    dialog.button_clicked.connect(choice.append)
    dialog.exec()
    return choice[0] if choice else "cancel"


def create_file_picker(parent, title: str, directory: Path, mode: str,
                       *, proposed_name: str = "", file_filter: str = "Scripts FAUJA (*.fja)"):
    if mode not in {"open", "save", "directory"}:
        raise ValueError("Unknown file picker mode")
    dialog = create_widget("file_dialog_islands", {"directory": str(directory)}, parent)
    dialog.setWindowFlags(Qt.WindowType.Dialog | Qt.WindowType.FramelessWindowHint)
    dialog.setProperty("fhudChromeTitleHidden", True)
    dialog.setProperty("fhudPreview", True)
    dialog.setWindowTitle(title)
    dialog.setMinimumSize(760, 480)
    dialog.setFileMode(QFileDialog.FileMode.Directory if mode == "directory"
                       else QFileDialog.FileMode.AnyFile if mode == "save"
                       else QFileDialog.FileMode.ExistingFile)
    dialog.setOption(QFileDialog.Option.ShowDirsOnly, mode == "directory")
    dialog.setAcceptMode(QFileDialog.AcceptMode.AcceptSave if mode == "save"
                         else QFileDialog.AcceptMode.AcceptOpen)
    dialog.setNameFilter(tr(parent, file_filter) if mode != "directory" else tr(parent, "Tous les dossiers (*)"))
    if mode == "save":
        dialog.setDefaultSuffix("fja")
    if proposed_name:
        dialog.selectFile(proposed_name)

    layout = dialog.layout()
    original = []
    while layout.count():
        position = layout.getItemPosition(layout.count() - 1)
        original.append((layout.takeAt(layout.count() - 1), position))
    for item, (row, column, row_span, column_span) in reversed(original):
        layout.addItem(item, row + 1, column, row_span, column_span)
    dialog.title_label = create_widget("label", {"text": title}, dialog)
    dialog.title_label.setObjectName("faujaDialogTitle")
    title_font = dialog.title_label.font()
    title_font.setPixelSize(19)
    title_font.setBold(True)
    dialog.title_label.setFont(title_font)
    layout.addWidget(dialog.title_label, 0, 0, 1, 3)
    actions = QHBoxLayout()
    actions.addStretch()
    dialog.cancel_button = create_widget("icon_button_outline", {
        "text": tr(parent, "Annuler"), "symbol": "close", "accessible_name": tr(parent, "Annuler la sélection"),
    }, dialog)
    dialog.choose_button = create_widget("icon_button_outline_green", {
        "text": tr(parent, "Enregistrer") if mode == "save" else tr(parent, "Choisir"),
        "symbol": "export", "accessible_name": tr(parent, "Confirmer la sélection"),
    }, dialog)
    actions.addWidget(dialog.cancel_button)
    actions.addWidget(dialog.choose_button)
    layout.addLayout(actions, 5, 0, 1, 3)
    layout.setContentsMargins(20, 18, 20, 18)
    dialog.cancel_button.clicked.connect(dialog.reject)
    dialog.choose_button.clicked.connect(dialog.accept)
    apply_theme(dialog, MODAL_THEME)
    dialog.title_label.setStyleSheet(
        f"color:{MODAL_THEME.accent}; background:transparent; padding:0 4px 10px 4px;"
        f"border-bottom:1px solid {MODAL_THEME.border_color};")
    return dialog


def choose_file(parent, title: str, directory: Path, mode: str,
                *, proposed_name: str = "") -> Path | None:
    dialog = create_file_picker(parent, title, directory, mode, proposed_name=proposed_name)
    try:
        if dialog.exec() != QDialog.DialogCode.Accepted or not dialog.selectedFiles():
            return None
        return Path(dialog.selectedFiles()[0])
    finally:
        # exec has unwound: read the selection first, then destroy the native
        # widget on this GUI thread, even when Python signal cycles remain.
        retire_file_picker(dialog)


def retire_file_picker(dialog):
    """Keep the picker alive until its GUI callbacks finish, then destroy it."""
    # QFileDialog's teardown can change its editable address combo. It must
    # not enqueue new styling callbacks while that combo is being destroyed.
    for combo in dialog.findChildren(QComboBox):
        combo.blockSignals(True)
    QTimer.singleShot(0, QApplication.instance(), lambda: delete(dialog))
