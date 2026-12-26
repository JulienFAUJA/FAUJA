# SPDX-License-Identifier: MPL-2.0
"""Création guidée de scripts FAUJA dans une surface FHUD."""

from __future__ import annotations

from FaujaLang.languages import localized
from .language import local_aliases, preferred_name

from pathlib import Path

from PySide6.QtCore import QEvent, QObject, QSignalBlocker, Qt
from PySide6.QtWidgets import (QBoxLayout, QCheckBox, QHBoxLayout, QLabel, QListWidget,
                               QListWidgetItem, QApplication, QFrame, QMenu, QPlainTextEdit,
                               QScrollArea, QSizePolicy, QStackedWidget, QToolButton,
                               QVBoxLayout, QWidget)

from FaujaLang import FaujaError
from FaujaLang.core import _read_value
from FaujaLang.script_draft import ScriptDraft
from FaujaLang.script_files import ScriptFileError, export_script, inspect_script
from FaujaLang.types import DimensionsValue
from fhud.ui import apply_theme, create_widget

from .dialogs import MODAL_THEME, choose_file
from .path_drop import PathDrop
from .keyword_badges import EXECUTABLE_ROLE, STABILITY_ROLE, KeywordSuggestionDelegate
from .script_examples import example_files, example_title, examples_for
from .syntax import FaujaHighlighter, KeywordDetailsHighlighter


def _button(parent, text: str, callback, *, primary: bool = False):
    component = "icon_button_outline_green" if primary else "icon_button_outline"
    widget = create_widget(component, {"text": text, "accessible_name": text}, parent)
    widget.clicked.connect(callback)
    return widget


def _small_button(parent, text: str, callback):
    widget = QToolButton(parent)
    widget.setText(text)
    widget.setAccessibleName(text)
    widget.setStyleSheet(
        f"QToolButton {{ color:{MODAL_THEME.foreground}; background:{MODAL_THEME.panel};"
        f" border:1px solid {MODAL_THEME.border_color}; border-radius:4px;"
        " padding:5px 9px; }"
        f"QToolButton:hover {{ border-color:{MODAL_THEME.accent}; }}")
    widget.clicked.connect(callback)
    return widget


class _Builder(QObject):
    def __init__(self, dialog, session):
        super().__init__(dialog)
        self.dialog = dialog
        self.session = session
        self.record = session.active
        self.texts = session.texts
        self.draft = ScriptDraft(session.editor.toPlainText(), session.catalog, language=session.language)
        self._selected = None
        self._build()
        dialog.installEventFilter(self)
        self.refresh()

    def eventFilter(self, watched, event):
        if watched is self.dialog and event.type() == QEvent.Type.Resize:
            self._set_responsive(event.size().width())
        return super().eventFilter(watched, event)

    def _set_responsive(self, width):
        compact = width < 1180
        narrow = width < 700
        self.columns.setDirection(QBoxLayout.Direction.TopToBottom if compact
                                  else QBoxLayout.Direction.LeftToRight)
        self.left.setMaximumWidth(16777215 if compact else 320)
        self.left.setMinimumHeight(220 if compact else 260)
        self.center.setMinimumHeight(260)
        self.right.setMinimumHeight(240)
        self.help_scroll.setMinimumHeight(200 if compact else 300)
        self.help_scroll.setMaximumHeight(240 if compact else 500)
        self.example_list.setFixedWidth(108 if narrow else 165 if compact else 185)
        self.description_heading.setText(self.texts("Description") if compact else self.texts("À quoi sert ce mot-clé ?"))
        self.example_heading.setText(self.texts("Exemples") if compact else self.texts("Exemples complets"))
        self.help_content.setStretch(0, 2 if compact else 1)
        self.help_content.setStretch(1, 4 if compact else 1)
        self.dialog.buttons["share"].setText(self.texts("Partager") if narrow else self.texts("Préparer le partage"))
        self.dialog.buttons["apply"].setText(self.texts("Appliquer") if narrow else self.texts("Appliquer à l'éditeur"))
        self.columns.invalidate()

    def _build(self):
        dialog = self.dialog
        ide = dialog.parentWidget()
        screen = ide.screen() if ide is not None else None
        screen = screen or QApplication.primaryScreen()
        area = screen.availableGeometry() if screen is not None else None
        width = min(2200, area.width() - 24) if area is not None else 1500
        height = min(1400, area.height() - 32) if area is not None else 900
        dialog.resize(width, height)
        dialog.setMinimumSize(min(600, width), min(500, height))
        if area is not None:
            dialog.move(area.left() + (area.width() - width) // 2,
                        area.top() + (area.height() - height) // 2)
        dialog.setWindowTitle(self.texts("Créer un script FAUJA"))
        dialog.setProperty("fhudTransparentWindow", True)
        dialog.setProperty("fhudPreview", True)
        panel = QWidget(dialog)
        layout = QVBoxLayout(panel)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(12)
        columns = QHBoxLayout()
        self.columns = columns
        columns.setContentsMargins(0, 0, 0, 0)
        columns.setSpacing(12)
        responsive = width < 1180
        if responsive:
            columns.setDirection(QBoxLayout.Direction.TopToBottom)

        left = QWidget(panel)
        self.left = left
        left.setMinimumWidth(250)
        left.setMaximumWidth(16777215 if responsive else 320)
        left_layout = QVBoxLayout(left)
        left_layout.addWidget(QLabel(self.texts("Actions du script"), left))
        self.verb_choice = create_widget("combo", {
            "items": [], "accessible_name": self.texts("Choisir une action"),
        }, left)
        self.verb_choice.view().setItemDelegate(
            KeywordSuggestionDelegate(self.verb_choice.view()))
        for verb in self.session.catalog.verbs():
            if not verb.executable:
                continue
            name = preferred_name(verb, self.session.language)
            if name is None:
                continue
            self.verb_choice.addItem(name, verb.canonical)
            availability = self.texts.help("Exécutable") if verb.executable else self.texts.help("Non-implémenté")
            self.verb_choice.setItemData(
                self.verb_choice.count() - 1,
                self.texts.help('{}\nStabilité : {}\n{}', localized(verb.localized_summaries, self.session.language, verb.summary), self.texts.help(verb.stability), availability),
                Qt.ItemDataRole.ToolTipRole)
            self.verb_choice.setItemData(self.verb_choice.count() - 1, verb.stability,
                                         STABILITY_ROLE)
            self.verb_choice.setItemData(self.verb_choice.count() - 1, True,
                                         EXECUTABLE_ROLE)
        self.verb_choice.view().setMouseTracking(True)
        self.verb_choice.view().entered.connect(self._verb_choice_hovered)
        left_layout.addWidget(self.verb_choice)
        left_layout.addWidget(_button(left, self.texts("Ajouter l’action"), self.add_action, primary=True))
        self.items = create_widget("list_widget_linear", {
            "items": [], "accessible_name": self.texts("Actions et imports du script"),
        }, left)
        self.items.currentItemChanged.connect(self._selection_changed)
        left_layout.addWidget(self.items, 1)
        order = QHBoxLayout()
        order.addWidget(_small_button(left, self.texts("Monter"), lambda: self.move_action(-1)))
        order.addWidget(_small_button(left, self.texts("Descendre"), lambda: self.move_action(1)))
        left_layout.addLayout(order)
        left_layout.addWidget(_button(left, self.texts("Retirer la sélection"), self.remove_action))
        left_layout.addWidget(_button(left, self.texts("Importer un script"), self.add_import))
        if responsive:
            left.setMinimumHeight(300)
        columns.addWidget(left)

        help_card = QWidget(panel)
        help_layout = QHBoxLayout(help_card)
        self.help_content = help_layout
        help_layout.setContentsMargins(0, 0, 0, 0)
        help_layout.setSpacing(16)
        description_panel = QWidget(help_card)
        self.description_panel = description_panel
        description_panel.setSizePolicy(QSizePolicy.Policy.Ignored,
                                        QSizePolicy.Policy.Expanding)
        description_layout = QVBoxLayout(description_panel)
        description_layout.setContentsMargins(0, 0, 0, 0)
        description_layout.setSpacing(6)
        help_title = QLabel(self.texts("À quoi sert ce mot-clé ?"), description_panel)
        self.description_heading = help_title
        help_title.setStyleSheet(
            f"font-size:18px; font-weight:700; color:{MODAL_THEME.accent};")
        description_layout.addWidget(help_title)
        self.description_frame = QFrame(description_panel)
        self.description_frame.setObjectName("description_code_frame")
        description_frame_layout = QVBoxLayout(self.description_frame)
        description_frame_layout.setContentsMargins(8, 8, 8, 8)
        self.description = QPlainTextEdit(self.description_frame)
        self.description.setReadOnly(True)
        self.description.setLineWrapMode(QPlainTextEdit.LineWrapMode.WidgetWidth)
        self.description.setMinimumWidth(0)
        self.description.setPlainText(
            self.texts.help("Choisissez un mot-clé dans le menu déroulant pour lire son descriptif complet."))
        self.description_highlighter = KeywordDetailsHighlighter(self.description.document(), texts=self.texts)
        self.description.setStyleSheet(
            f"font-size:15px; color:{MODAL_THEME.foreground}; background:transparent;"
            "border:0; padding:2px;")
        description_frame_layout.addWidget(self.description)
        description_layout.addWidget(self.description_frame, 1)
        help_layout.addWidget(description_panel, 1)
        self.example_panel = QWidget(help_card)
        self.example_panel.setSizePolicy(QSizePolicy.Policy.Ignored,
                                         QSizePolicy.Policy.Expanding)
        example_layout = QVBoxLayout(self.example_panel)
        example_layout.setContentsMargins(0, 0, 0, 0)
        example_layout.setSpacing(6)
        example_title = QLabel(self.texts("Exemples complets"), self.example_panel)
        self.example_heading = example_title
        example_title.setStyleSheet(
            f"font-size:18px; font-weight:700; color:{MODAL_THEME.accent};")
        example_layout.addWidget(example_title)
        self.example_frame = QFrame(self.example_panel)
        self.example_frame.setObjectName("example_code_frame")
        frame_style = (
            f"QFrame#description_code_frame, QFrame#example_code_frame {{"
            f" background:{MODAL_THEME.panel}; border:1px solid {MODAL_THEME.border_color};"
            " border-radius:6px; }")
        self.description_frame.setStyleSheet(frame_style)
        self.example_frame.setStyleSheet(frame_style)
        example_frame_layout = QHBoxLayout(self.example_frame)
        example_frame_layout.setContentsMargins(8, 8, 8, 8)
        example_frame_layout.setSpacing(8)
        self.example_list = QListWidget(self.example_frame)
        self.example_list.setObjectName("example_navigation")
        self.example_list.setWordWrap(True)
        self.example_list.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.example_list.setStyleSheet(
            f"QListWidget {{ background:transparent; color:{MODAL_THEME.foreground};"
            " border:0; outline:0; font-size:13px; }"
            "QListWidget::item { padding:6px 4px; margin:2px 0; }"
            f"QListWidget::item:selected {{ background:{MODAL_THEME.panel};"
            f" color:{MODAL_THEME.accent}; border-left:2px solid {MODAL_THEME.accent}; }}")
        self.example_pages = QStackedWidget(self.example_frame)
        self.example_pages.setMinimumWidth(0)
        self.example_list.currentRowChanged.connect(self.example_pages.setCurrentIndex)
        self.example_highlighters = []
        example_frame_layout.addWidget(self.example_list)
        example_frame_layout.addWidget(self.example_pages, 1)
        example_layout.addWidget(self.example_frame, 1)
        help_layout.addWidget(self.example_panel, 1)
        self.help_scroll = QScrollArea(panel)
        self.help_scroll.setWidgetResizable(True)
        self.help_scroll.setFrameShape(QScrollArea.Shape.NoFrame)
        self.help_scroll.setMinimumHeight(200 if responsive else 300)
        self.help_scroll.setMaximumHeight(240 if responsive else 500)
        self.help_scroll.setWidget(help_card)
        layout.addWidget(self.help_scroll)

        center = QWidget(panel)
        self.center = center
        center.setMinimumWidth(470)
        center_layout = QVBoxLayout(center)
        center_layout.addWidget(QLabel(self.texts("Attributs et valeurs"), center))
        self.form_scroll = QScrollArea(center)
        self.form_scroll.setWidgetResizable(True)
        self.form_scroll.setFrameShape(QScrollArea.Shape.NoFrame)
        self.form_scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.form_body = QWidget(self.form_scroll)
        self.form_layout = QVBoxLayout(self.form_body)
        self.form_scroll.setWidget(self.form_body)
        center_layout.addWidget(self.form_scroll, 1)
        if responsive:
            center.setMinimumHeight(450)
        columns.addWidget(center, 1)

        right = QWidget(panel)
        self.right = right
        right.setMinimumWidth(390)
        right_layout = QVBoxLayout(right)
        right_layout.addWidget(QLabel(self.texts("Code FAUJA généré"), right))
        self.preview = create_widget("text_edit", {"text": "", "read_only": True}, right)
        self.preview.setLineWrapMode(QPlainTextEdit.LineWrapMode.NoWrap)
        self.highlighter = FaujaHighlighter(self.preview.document())
        right_layout.addWidget(self.preview, 1)
        self.status = QLabel("", right)
        self.status.setWordWrap(True)
        right_layout.addWidget(self.status)
        if responsive:
            right.setMinimumHeight(380)
        columns.addWidget(right, 1)
        columns_widget = QWidget(panel)
        columns_widget.setLayout(columns)
        layout.addWidget(columns_widget, 1)
        self.content_scroll = QScrollArea(dialog)
        self.content_scroll.setWidgetResizable(True)
        self.content_scroll.setFrameShape(QScrollArea.Shape.NoFrame)
        self.content_scroll.setWidget(panel)
        dialog.body.insertWidget(7, self.content_scroll)
        dialog.body.takeAt(8)
        dialog.body.setStretchFactor(self.content_scroll, 1)
        self._set_responsive(width)
        apply_theme(dialog, MODAL_THEME)
        self.verb_choice.currentIndexChanged.connect(self._verb_choice_changed)
        self.verb_choice.activated.connect(self._verb_choice_changed)
        self._verb_choice_changed(self.verb_choice.currentIndex())
        self.preview.setStyleSheet(
            f"background:{MODAL_THEME.panel}; color:{MODAL_THEME.foreground};"
            f"border:1px solid {MODAL_THEME.border_color}; padding:8px;")

    def _selected_key(self):
        item = self.items.currentItem()
        return item.data(256) if item is not None else None

    def _values(self, verb, definition):
        if (definition.canonical == "TYPE" and verb.canonical in {"EXTRAIRE", "SEARCH"}
                or verb.origin == "builtin" and definition.choices and (
                    not definition.value_provider or definition.value_type == "NUDENET_CLASS")):
            return self.session.catalog.suggested_values(verb, definition, "", {}, self.session.language)
        return definition.choices

    def _verb_description(self, verb):
        aliases = local_aliases(verb, self.session.language)
        lines = [self.draft.name(verb)]
        if aliases:
            lines.append(self.texts.help("Alias : ") + ", ".join(aliases))
        if hint := localized(verb.localized_summaries, self.session.language, verb.summary):
            lines.extend(("", hint))

        def describe_attribute(definition, depth=0):
            indent = "  " * depth
            required = self.texts.help(" (obligatoire)") if definition.required else ""
            repeatable = self.texts.help(" (répétable)") if definition.repeatable else ""
            hint = localized(definition.localized_summaries, self.session.language, definition.summary)
            summary = f" — {hint}" if hint else ""
            value_hint = self._attribute_value_hint(definition)
            values = self._values(verb, definition)
            choices = self.texts.help("; Valeurs possibles : {}", ", ".join(values)) if values else ""
            lines.append(
                f"{indent}• .{self.draft.name(definition)}: {value_hint}"
                f"{required}{repeatable}{summary}{choices}")
            for child in definition.children:
                describe_attribute(child, depth + 1)

        if verb.attributes:
            lines.extend(("", self.texts.help("Attributs disponibles :")))
            for attribute in verb.attributes:
                describe_attribute(attribute)
        if verb.based_on:
            lines.extend(("", self.texts.help('Dérivé de : {}', verb.based_on)))
        return "\n".join(lines)

    def _attribute_value_hint(self, definition):
        if definition.choices:
            return self.texts.help("choisir une valeur proposée")
        if definition.children:
            return self.texts.help("bloc d'attributs imbriqués")
        hints = {
            "DESTINATION": self.texts.help('chemin d’un dossier, ex. "C:/Utilisateurs/"'),
            "FILEPATH": self.texts.help('chemin d’un fichier, ex. "C:/Images/photo.png"'),
            "FILENAME": self.texts.help('nom de fichier, ex. "photo.png"'),
            "EXT": self.texts.help("extension de fichier, ex. png"),
            "TARGET": self.texts.help("identifiant du logiciel cible"),
            "TEXT": self.texts.help('texte entre guillemets ou référence FAUJA, ex. %NOM ou %UPPER'),
            "SIZE": "nombre",
            "WIDTH": self.texts.help("nombre de pixels"),
            "HEIGHT": self.texts.help("nombre de pixels"),
            "PIXEL_COUNT": self.texts.help("nombre de pixels"),
            "DURATION": self.texts.help("durée numérique"),
            "VALUE": self.texts.help("valeur du même type que le champ testé"),
        }
        return hints.get(definition.canonical,
                         self.texts.help("valeur simple : texte, nombre, booléen ou référence %NOM/%VERBE"))

    def _show_verb_description(self, verb):
        if verb is not None:
            self.description.setPlainText(self._verb_description(verb))
            self._show_examples(verb)

    def _show_examples(self, verb):
        self.example_list.clear()
        while self.example_pages.count():
            page = self.example_pages.widget(0)
            self.example_pages.removeWidget(page)
            page.deleteLater()
        self.example_highlighters.clear()
        if verb is None:
            return
        for example in examples_for(verb):
            title = example_title(example.title, self.texts)
            files = example_files(example.files, self.texts, self.session.catalog)
            for index, (filename, source) in enumerate(files):
                label = title if index == 0 else f"  {filename}"
                item = QListWidgetItem(label)
                item.setToolTip(title if index == 0 else filename)
                self.example_list.addItem(item)
                page = QWidget(self.example_pages)
                page_layout = QVBoxLayout(page)
                page_layout.setContentsMargins(0, 0, 0, 0)
                page_layout.addWidget(self._example_editor(source, page, filename))
                self.example_pages.addWidget(page)
        if self.example_list.count():
            self.example_list.setCurrentRow(0)

    def _example_editor(self, source, parent, filename):
        editor = QPlainTextEdit(parent)
        editor.setReadOnly(True)
        editor.setLineWrapMode(QPlainTextEdit.LineWrapMode.NoWrap)
        editor.setPlainText(source)
        editor.setStyleSheet(
            f"background:transparent; color:{MODAL_THEME.foreground};"
            "border:0; padding:2px;")
        if filename.casefold().endswith(".fja"):
            self.example_highlighters.append(FaujaHighlighter(editor.document()))
        return editor

    def _verb_choice_hovered(self, index):
        canonical = index.data(Qt.ItemDataRole.UserRole)
        self._show_verb_description(self.session.catalog.resolve_verb(canonical))

    def _verb_choice_changed(self, index):
        if index < 0:
            return
        canonical = self.verb_choice.itemData(index, Qt.ItemDataRole.UserRole)
        self._show_verb_description(self.session.catalog.resolve_verb(canonical))

    def refresh(self, selected=None):
        if selected is None:
            selected = self._selected_key()
        self._update_preview()
        try:
            actions = self.draft.actions()
            imports = self.draft.imports()
        except (FaujaError, ValueError) as error:
            self.status.setText(self.texts('Code à corriger : {}', self.texts.diagnostic(error)))
            return
        entries = [(item.line, "action", index, item.verb) for index, item in enumerate(actions)]
        entries += [(item.line, "import", index, self.texts('Script lié · {}', item.reference))
                    for index, item in enumerate(imports)]
        with QSignalBlocker(self.items):
            self.items.clear()
            for _, kind, index, name in sorted(entries):
                entry = QListWidgetItem(name)
                entry.setData(256, (kind, index))
                self.items.addItem(entry)
                if (kind, index) == selected:
                    self.items.setCurrentItem(entry)
            if self.items.currentItem() is None and self.items.count():
                self.items.setCurrentRow(0)
        self._selected = self._selected_key()
        self._render_form()
        self._validate()

    def _update_preview(self):
        position = self.preview.verticalScrollBar().value()
        self.preview.setPlainText(self.draft.source)
        self.preview.verticalScrollBar().setValue(position)

    def _validate(self):
        try:
            path = self._source_path()
            report = inspect_script(path, self.session.catalog, source_override=self.draft.source)
        except (ScriptFileError, FaujaError) as error:
            self.status.setText(self.texts('À corriger avant partage : {}', self.texts.diagnostic(error)))
        else:
            count = len(report.dependencies)
            self.status.setText(self.texts('Script vérifié · {} fichier(s) lié(s)', count))

    def _source_path(self) -> Path:
        return self.record.path or self.session.scripts_dir / "Sans titre.fja"

    def _clear_form(self):
        while self.form_layout.count():
            item = self.form_layout.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.hide()
                widget.deleteLater()

    def _render_form(self):
        self._clear_form()
        selected = self._selected
        if selected is None:
            self.form_layout.addWidget(QLabel(self.texts("Ajoutez une action pour commencer."), self.form_body))
        elif selected[0] == "import":
            imported = self.draft.imports()[selected[1]]
            self.form_layout.addWidget(QLabel(self.texts('Fichier requis : {}', imported.reference), self.form_body))
            for index, field in enumerate(imported.fields):
                self._import_field(selected[1], index, field)
        else:
            action = self.draft.actions()[selected[1]]
            verb = self.session.catalog.resolve_verb(action.verb)
            self._attributes(selected[1], action.attributes, verb, (), ())
            self._add_attribute_row(selected[1], (), self.texts("Ajouter un attribut"))
        self.form_layout.addStretch()

    def _attributes(self, action, attributes, verb, parent, names):
        for index, attribute in enumerate(attributes):
            path = (*parent, index)
            instruction = self.draft.actions()[action]
            try:
                definition, _ = self.draft._definition(instruction, verb, path)
            except ValueError:
                definition = None
            if definition is None:
                self.form_layout.addWidget(QLabel(self.texts('Champ inconnu : {}', attribute.name), self.form_body))
                continue
            self._attribute_row(action, path, attribute, definition, verb)
            self._attributes(action, attribute.children, verb, path,
                             (*names, definition.canonical))
            if self.draft.available_attributes(action, path):
                self._add_attribute_row(action, path, self.texts("Ajouter un sous-attribut"))

    def _attribute_row(self, action, path, attribute, definition, verb):
        choices = self._values(verb, definition)
        row = QWidget(self.form_body)
        layout = QVBoxLayout(row)
        layout.setContentsMargins(14 * (len(path) - 1), 6, 4, 6)
        layout.setSpacing(5)
        title = "." + self.draft.name(definition) + (" *" if definition.required else "")
        hint = localized(definition.localized_summaries, self.session.language, definition.summary)
        label = QLabel(title + (f" — {hint}" if hint else ""), row)
        label.setWordWrap(True)
        layout.addWidget(label)
        if attribute.children:
            layout.addWidget(QLabel(self.texts("Sous-attributs ci-dessous"), row))
        else:
            value_row = QVBoxLayout()
            edit_row = QHBoxLayout()
            if choices:
                input_widget = create_widget("combo", {"items": ["", *choices]}, row)
                input_widget.setEditable(True)
                input_widget.setCurrentText(attribute.value or "")
                input_widget.activated.connect(
                    lambda _index, w=input_widget, a=action, p=path:
                    self._set_value(a, p, w.currentText(), False))
                input_widget.lineEdit().editingFinished.connect(
                    lambda w=input_widget, a=action, p=path:
                    self._set_value(a, p, w.currentText(), False))
            else:
                input_widget = create_widget("line_edit", {
                    "placeholder": self.texts("Valeur directe") if definition.children else self.texts("Valeur"),
                    "accessible_name": self.texts('Valeur de {}', self.draft.name(definition)),
                }, row)
                input_widget.setText(attribute.value or "")
            edit_row.addWidget(input_widget)
            edit_row.addWidget(self._paste_button(row, action, path, definition))
            value_row.addLayout(edit_row)
            raw = QCheckBox(self.texts("Sans guillemets"), row)
            raw.setChecked(not attribute.quoted and attribute.value is not None)
            raw.setToolTip(self.texts("Cocher pour une valeur FAUJA non citée, dont %NOM"))
            raw.setVisible(not bool(choices))
            value_row.addWidget(raw)
            layout.addLayout(value_row)
            if not choices:
                input_widget.editingFinished.connect(
                    lambda w=input_widget, box=raw, a=action, p=path:
                    self._set_value(a, p, w.text(), not box.isChecked()))
                raw.toggled.connect(lambda _checked, w=input_widget, box=raw, a=action, p=path:
                                    self._set_value(a, p, w.text(), not box.isChecked()))
                if definition.value_type in {"FILEPATH", "FOLDERPATH", "PATH"}:
                    def commit_drop(value, w=input_widget, box=raw, a=action, p=path):
                        w.setText(value)
                        with QSignalBlocker(box):
                            box.setChecked(False)
                        self._set_value(a, p, value, True)
                    PathDrop(input_widget, definition.value_type, commit_drop)
        actions = QHBoxLayout()
        if attribute.children and definition.value_type == "DIMENSIONS":
            actions.addWidget(self._paste_button(row, action, path, definition))
        if definition.canonical in {"FILEPATH", "DESTINATION"}:
            actions.addWidget(_small_button(row, self.texts("Parcourir"), lambda a=action, p=path,
                                            name=definition.canonical: self._choose_path(a, p, name)))
        if definition.canonical in {"THEN", "ELSE"}:
            actions.addWidget(_small_button(row, self.texts("Choisir un script"), lambda a=action, p=path:
                                            self._choose_branch(a, p)))
        actions.addWidget(_small_button(row, self.texts("Retirer ce champ"), lambda a=action, p=path:
                                        self._remove_attribute(a, p)))
        actions.addStretch()
        layout.addLayout(actions)
        self.form_layout.addWidget(row)

    def _paste_button(self, parent, action, path, definition):
        wand = _small_button(parent, "🪄", lambda: None)
        wand.setAccessibleName(self.texts('Coller une valeur copiée dans {}', definition.canonical))
        wand.setToolTip(self.texts("Coller une valeur copiée compatible avec ce champ"))
        menu = QMenu(wand)
        wand.setMenu(menu)
        wand.setPopupMode(QToolButton.ToolButtonPopupMode.InstantPopup)
        menu.aboutToShow.connect(lambda m=menu, a=action, p=path, d=definition:
                                 self._populate_paste_menu(m, a, p, d))
        self._populate_paste_menu(menu, action, path, definition)
        return wand

    def _populate_paste_menu(self, menu, action, path, definition):
        menu.clear()
        values = self.session.value_shelf.compatible(definition.value_type)
        if not values:
            empty = menu.addAction(self.texts("Aucune valeur copiée compatible"))
            empty.setEnabled(False)
            return
        for value in values:
            item = menu.addAction(value.label)
            item.triggered.connect(lambda _checked=False, a=action, p=path, v=value:
                                   self._paste_copied(a, p, v))

    def _paste_copied(self, action, path, value):
        if isinstance(value.value, DimensionsValue):
            self._change(lambda: self.draft.set_dimensions(action, path, value.value),
                         ("action", action))
            return
        self._set_value(action, path, value.text,
                        value.type_name not in {"TAILLE", "INTEGER", "NUMBER"})

    def _import_field(self, block, index, field):
        row = QWidget(self.form_body)
        layout = QVBoxLayout(row)
        layout.addWidget(QLabel("." + field.name, row))
        value_row = QVBoxLayout()
        edit = create_widget("line_edit", {"accessible_name": self.texts('Valeur importée {}', field.name)}, row)
        value = field.value
        try:
            edit.setText(_read_value(value, field.line, 1) or "")
        except FaujaError:
            edit.setText(value)
        value_row.addWidget(edit)
        raw = QCheckBox(self.texts("Sans guillemets"), row)
        raw.setChecked(not value.startswith(('"', "'")))
        value_row.addWidget(raw)
        layout.addLayout(value_row)
        edit.editingFinished.connect(lambda b=block, i=index, w=edit, box=raw:
                                     self._set_import(b, i, w.text(), not box.isChecked()))
        raw.toggled.connect(lambda _checked, b=block, i=index, w=edit, box=raw:
                            self._set_import(b, i, w.text(), not box.isChecked()))
        self.form_layout.addWidget(row)

    def _add_attribute_row(self, action, parent, title):
        options = self.draft.available_attributes(action, parent)
        if not options:
            return
        row = QWidget(self.form_body)
        layout = QVBoxLayout(row)
        layout.addWidget(QLabel(title, row))
        choice = create_widget("combo", {"items": [self.draft.name(item) for item in options]}, row)
        layout.addWidget(choice)
        layout.addWidget(_small_button(row, self.texts("Ajouter"), lambda a=action, p=parent, c=choice:
                                       self._add_attribute(a, p, c.currentText())))
        self.form_layout.addWidget(row)

    def _selection_changed(self, current, previous):
        self._selected = self._selected_key()
        self._render_form()

    def _change(self, operation, selected=None):
        try:
            operation()
        except (ValueError, IndexError, ScriptFileError) as error:
            self.status.setText(self.texts.diagnostic(error))
            return
        self.refresh(selected)

    def add_action(self):
        index = len(self.draft.actions())
        self._change(lambda: self.draft.add_action(self.verb_choice.currentData()),
                     ("action", index))

    def add_import(self):
        path = choose_file(self.dialog, self.texts("Importer un script FAUJA"),
                           self.record.path.parent if self.record.path else self.session.scripts_dir, "open")
        if path is None:
            return
        index = len(self.draft.imports())
        self._change(lambda: self.draft.add_import(path,
                     self.record.path.parent if self.record.path else None), ("import", index))

    def move_action(self, direction):
        selected = self._selected_key()
        if selected is not None and selected[0] == "action":
            self._change(lambda: self.draft.move_action(selected[1], direction),
                         ("action", selected[1] + direction))

    def remove_action(self):
        selected = self._selected_key()
        if selected is None:
            return
        if selected[0] == "action":
            self._change(lambda: self.draft.remove_action(selected[1]))
        else:
            self._change(lambda: self.draft.remove_import(selected[1]))

    def _add_attribute(self, action, parent, name):
        self._change(lambda: self.draft.add_attribute(action, parent, name), ("action", action))

    def _remove_attribute(self, action, path):
        self._change(lambda: self.draft.remove_attribute(action, path), ("action", action))

    def _set_value(self, action, path, value, quoted):
        try:
            self.draft.set_value(action, path, value, quoted=quoted)
        except (ValueError, IndexError) as error:
            self.status.setText(self.texts.diagnostic(error))
            return
        self._update_preview()
        self._validate()

    def _set_import(self, block, field, value, quoted):
        try:
            self.draft.set_import_value(block, field, value, quoted=quoted)
        except (ValueError, IndexError) as error:
            self.status.setText(self.texts.diagnostic(error))
            return
        self._update_preview()
        self._validate()

    def _choose_path(self, action, path, name):
        mode = "directory" if name == "DESTINATION" else "open"
        chosen = choose_file(self.dialog, self.texts("Choisir un chemin"), Path.cwd(), mode)
        if chosen is not None:
            self._set_value(action, path, str(chosen), True)

    def _choose_branch(self, action, path):
        root = self._source_path().parent
        chosen = choose_file(self.dialog, self.texts("Script de la branche"), root, "open")
        if chosen is None:
            return
        try:
            relative = chosen.resolve().relative_to(root.resolve())
        except ValueError:
            self.status.setText(self.texts("Placez le script de la branche à côté du script principal"))
            return
        parts = (*relative.parts[:-1], relative.stem)
        if relative.suffix.lower() != ".fja" or not all(part.isidentifier() for part in parts):
            self.status.setText(self.texts("Le nom du script doit être un identifiant FAUJA (.fja)"))
            return
        self._set_value(action, path, "SCRIPT." + ".".join(parts).upper(), False)

    def apply_to_editor(self):
        if not self._ready():
            return False
        try:
            index = self.session.documents.index(self.record)
        except ValueError:
            self.status.setText(self.texts("L'onglet du script a été fermé"))
            return False
        self.session.tabs.setCurrentIndex(index)
        self.session.editor.setPlainText(self.draft.source)
        self.session.window.nodes["status"].setText(self.texts("Script visuel appliqué à l’éditeur"))
        return True

    def _ready(self):
        try:
            path = self._source_path()
            inspect_script(path, self.session.catalog, source_override=self.draft.source)
        except (ScriptFileError, FaujaError) as error:
            self.status.setText(self.texts('À corriger : {}', self.texts.diagnostic(error)))
            return False
        return True

    def share(self):
        if not self.apply_to_editor() or not self.session.save():
            return False
        destination = choose_file(self.dialog, self.texts("Dossier de partage"), self.session.scripts_dir,
                                  "directory")
        if destination is None:
            return False
        try:
            report = export_script(self.session.path, destination)
        except ScriptFileError as error:
            self.status.setText(self.texts('Partage impossible : {}', self.texts.diagnostic(error)))
            return False
        files = sorted(path.relative_to(report).as_posix() for path in report.rglob("*.fja"))
        self.status.setText(self.texts("Fichiers à envoyer : ") + ", ".join(files))
        return True


def create_builder_dialog(session):
    dialog = create_widget("dialog_separated", {
        "title": session.texts("CRÉER UN SCRIPT FAUJA"),
        "message": session.texts("Choisissez des actions, renseignez leurs attributs, puis vérifiez le code FAUJA."),
        "details": "",
        "buttons": [
            {"id": "close", "text": session.texts("Fermer"), "role": "reject"},
            {"id": "share", "text": session.texts("Préparer le partage"), "role": "action"},
            {"id": "apply", "text": session.texts("Appliquer à l'éditeur"), "role": "action",
             "primary": True},
        ],
    }, session.window)
    builder = _Builder(dialog, session)
    dialog.button_clicked.connect(lambda action: builder.share() if action == "share"
                                  else builder.apply_to_editor() if action == "apply" else None)
    dialog.builder = builder
    for name in ("draft", "verb_choice", "preview", "status", "items", "description",
                 "example_list", "example_pages"):
        setattr(dialog, name, getattr(builder, name))
    for name in ("add_action", "refresh", "apply_to_editor", "share"):
        setattr(dialog, name, getattr(builder, name))
    dialog.open()
    return dialog
