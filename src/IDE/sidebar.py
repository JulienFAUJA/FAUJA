# SPDX-License-Identifier: MPL-2.0
"""Consultation du catalogue de mots-clés dans la barre latérale."""

from __future__ import annotations

from FaujaLang.languages import localized

from weakref import WeakKeyDictionary

from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QTextCursor, QTextFrameFormat
from PySide6.QtWidgets import (QHBoxLayout, QLineEdit, QListWidget,
                               QListWidgetItem, QTextEdit, QStackedWidget,
                               QTabWidget, QWidget)

from fhud.ui import create_widget

from .saved_values import VALUE_KINDS, SavedValue, load_values, save_values
from .catalog_rows import attach_action_row
from .keyword_badges import (EXECUTABLE_ROLE, STABILITY_ROLE,
                             KeywordSuggestionDelegate)
from .dialogs import (create_preview_dialog, keyword_explanations_for_source,
                      keyword_explanations_for_template)
from .script_examples import example_files, example_title
from .syntax import EXAMPLES_HEADING, KeywordDetailsHighlighter
from .tab_chrome import EditorOutline
from .language import local_aliases, preferred_name
from FaujaLang.types import normalize_type
from FaujaLang.documentation import display_path, field_help, field_rows
from FaujaLang.properties_examples import syntax_examples


def _type_description(value, help_text):
    canonical = normalize_type(value)
    description = {"STRING": "texte", "INTEGER": "entier", "NUMBER": "nombre",
                   "ARRAY": "liste", "OBJECT": "objet", "BOOLEAN": "booléen",
                   "PATH": "chemin", "FILEPATH": "chemin de fichier",
                   "FOLDERPATH": "chemin de dossier"}.get(canonical)
    if canonical == "ANY":
        return help_text("non déclaré ; à vérifier à l'exécution")
    return f"{help_text(description)} ({canonical})" if description else help_text(canonical)


def keyword_at_cursor(editor, catalog, line=None):
    """Résout le mot-clé de la ligne courante dans son contexte de script."""
    verb = None
    stack = []
    current_line = editor.textCursor().blockNumber() if line is None else line
    for number, raw in enumerate(editor.toPlainText().splitlines()):
        if number > current_line:
            break
        stripped = raw.strip()
        if not stripped or stripped.startswith("#"):
            if number == current_line:
                return None
            continue
        depth = len(raw[:len(raw) - len(raw.lstrip(" \t"))].expandtabs(4)) // 4
        name = stripped.partition(":")[0]
        if depth == 0:
            verb = catalog.resolve_verb(name)
            stack.clear()
            if number == current_line:
                return (verb, None) if verb else None
            continue
        while stack and stack[-1][0] >= depth:
            stack.pop()
        parent = tuple(item[1] for item in stack)
        attribute = (catalog.resolve_attribute(verb, parent, name[1:])
                     if verb and name.startswith(".") else None)
        if number == current_line:
            return (verb, attribute, (*parent, attribute.canonical)) if attribute else None
        if attribute:
            stack.append((depth, attribute.canonical))
    return None


class SidebarCatalog:
    """Onglets de navigation et fiche de référence, sans modifier le catalogue."""

    def __init__(self, panes, editor, catalog):
        self.panes = panes
        self.texts = panes.window.ide_session.texts
        self.editor = editor
        self.catalog = catalog
        tabs = QTabWidget(panes.sidebar)
        tabs.setObjectName("sidebar_tabs")
        tabs.tabBar().setUsesScrollButtons(True)
        font = tabs.tabBar().font()
        font.setPointSize(11)
        tabs.tabBar().setFont(font)
        tabs.setStyleSheet(
            "QTabWidget::pane { border:0; background:#07182b; }"
            "QTabBar::tab { width:95px; min-width:0; padding:10px 8px;"
            "color:#d7eaf5; background:#07182b;"
            "border:1px solid #267196; border-bottom:0;"
            "border-top-left-radius:6px; border-top-right-radius:6px; }"
            "QTabBar::tab:selected { color:#d7ffff; background:#07182b;"
            "border-color:#00e5ff; border-bottom:0; }"
            "QTabBar::tab:hover { color:#ffffff; background:#123047; border-color:#70f5ff; }"
        )
        self.tabs = tabs
        self.explorer_page = QWidget()
        self.properties_page = QWidget()
        self.scripts_page = QWidget()
        tabs.addTab(self.explorer_page, "Explorateur")
        tabs.addTab(self.properties_page, "Propriétés")
        tabs.addTab(self.scripts_page, "Scripts")
        self.lower_stack = QStackedWidget(panes.lower_frame)
        self.search_page = QWidget()
        self.values_page = QWidget()
        self.personal_page = QWidget()
        for page in (self.search_page, self.values_page, self.personal_page):
            self.lower_stack.addWidget(page)
        self.values_title = create_widget("label", {"text": "Variables enregistrées"}, self.values_page)
        self.saved_values = create_widget("list_widget_linear", {
            "items": [], "accessible_name": "Valeurs personnelles enregistrées",
        }, self.values_page)
        self.editing_value_row = None
        self.value_kind = create_widget("combo", {
            "items": list(VALUE_KINDS), "accessible_name": "Type de variable",
        }, self.values_page)
        self.value_input = create_widget("line_edit", {
            "placeholder": "Valeur", "accessible_name": "Valeur de la variable",
        }, self.values_page)
        self.boolean_value = create_widget("combo", {
            "items": ["true", "false"], "accessible_name": "Valeur booléenne",
        }, self.values_page)
        self.alias_input = create_widget("line_edit", {
            "placeholder": "Alias (facultatif)", "accessible_name": "Alias facultatif de la variable",
        }, self.values_page)
        self.add_value_button = create_widget("icon_button_outline_green", {
            "text": "Ajouter", "symbol": "new", "accessible_name": "Ajouter une valeur personnelle",
        }, self.values_page)
        self.remove_value_button = create_widget("icon_button_outline", {
            "text": "Retirer", "symbol": "close", "accessible_name": "Retirer la valeur sélectionnée",
        }, self.values_page)
        self.add_value_button.clicked.connect(self.add_value)
        self.value_kind.currentIndexChanged.connect(lambda _: self._set_value_kind(self.value_kind.currentData()))
        self.value_input.returnPressed.connect(self.add_value)
        self.alias_input.returnPressed.connect(self.add_value)
        self.remove_value_button.clicked.connect(self.remove_selected_value)
        self.saved_values.currentItemChanged.connect(
            lambda item, _: self.remove_value_button.setEnabled(item is not None))
        self.saved_values.itemDoubleClicked.connect(lambda _: self.insert_selected_value())
        self.values_path = panes.window.ide_session.scripts_dir / "values.json"
        self.refresh_values()
        self.remove_value_button.setEnabled(False)
        for i, kind in enumerate(VALUE_KINDS):
            self.value_kind.setItemData(i, kind)
        self._set_value_kind(self.value_kind.currentData())
        self.builtin_title = create_widget("label", {"text": "Scripts intégrés"}, self.scripts_page)
        self.builtin_scripts = create_widget("list_widget_linear", {
            "items": [], "accessible_name": "Scripts intégrés FAUJA",
        }, self.scripts_page)
        self.builtin_scripts.setMinimumHeight(0)
        self.language = panes.window.ide_session.language
        self.refresh_builtins()
        self.builtin_scripts.currentItemChanged.connect(self._select_builtin)
        self.builtin_scripts.itemDoubleClicked.connect(lambda _: self.import_selected_builtin())
        self.saved_title = create_widget("label", {"text": "Scripts personnels"}, self.personal_page)
        self.saved_title.setToolTip("Scripts personnels")
        self.saved_title.setAccessibleName("Scripts personnels")
        self.saved_filter = create_widget("line_edit", {
            "placeholder": "Filtrer les scripts…", "accessible_name": "Filtrer les scripts personnels",
        }, self.personal_page)
        self.saved_scripts = create_widget("list_widget_linear", {
            "items": [], "accessible_name": "Scripts personnels enregistrés",
            "tooltip": "Scripts du dossier personnel FAUJA",
        }, self.personal_page)
        self.saved_scripts.setMinimumHeight(0)
        self.saved_scripts.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        pages = QWidget(self.personal_page)
        self.saved_navigation = pages
        navigation = QHBoxLayout(pages)
        navigation.setContentsMargins(0, 0, 0, 0)
        navigation.setSpacing(2)
        self.saved_previous = create_widget("button_glow_cyan", {
            "text": "‹", "accessible_name": "Page précédente des scripts", "tooltip": "Précédent",
        }, pages)
        self.saved_next = create_widget("button_glow_cyan", {
            "text": "›", "accessible_name": "Page suivante des scripts", "tooltip": "Suivant",
        }, pages)
        self.saved_page_label = create_widget("label", {"text": ""}, pages)
        self.saved_page_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.saved_page_label.setWordWrap(False)
        for button in (self.saved_previous, self.saved_next):
            button.setFixedSize(38, 34)
        navigation.addWidget(self.saved_previous)
        navigation.addWidget(self.saved_page_label, 1)
        navigation.addWidget(self.saved_next)
        # Rich text frames keep the examples individually bordered and selectable
        # within the same scrollable document. FHUD text_edit is a plain-text control.
        self.details = QTextEdit(self.properties_page)
        self.details.setReadOnly(True)
        self.details.setAccessibleName("Propriétés et exemples de syntaxe FAUJA")
        self._shown_definition = None
        self._last_inserted = WeakKeyDictionary()
        self.details.setFrameShape(QTextEdit.Shape.NoFrame)
        self.details.setStyleSheet("background:#07182b; color:#e1f5ff; border:0;")
        self.details.setPlainText("Placez le curseur sur un mot-clé du script.")
        self.details_highlighter = KeywordDetailsHighlighter(
            self.details.document(), code_font_family=editor.font().family(), texts=self.texts)
        self.search_title = create_widget("label", {"text": "Recherche"}, self.search_page)
        self.search_input = QLineEdit(self.search_page)
        self.search_input.setStyleSheet("background:#09243a; color:#e1f5ff; border:1px solid #267196;")
        self.search_input.setPlaceholderText("Rechercher un mot-clé…")
        self.search_input.setAccessibleName("Rechercher un mot-clé disponible")
        self.search_results = QListWidget(self.search_page)
        self.search_results.setItemDelegate(KeywordSuggestionDelegate(self.search_results))
        self.search_results.setStyleSheet("background:#07182b; color:#e1f5ff; border:0;"
                                          "QListWidget::item:selected { background:#155373; }")
        self.search_results.setAccessibleName("Mots-clés disponibles")
        for title in (self.search_title, self.values_title, self.saved_title):
            title_font = title.font()
            title_font.setPixelSize(17)
            title.setFont(title_font)
        self.search_input.textChanged.connect(self.refresh_search)
        self.search_results.currentItemChanged.connect(self._show_result)
        tabs.currentChanged.connect(self._select_lower_page)
        editor.cursorPositionChanged.connect(self.show_focused_keyword)
        editor.textChanged.connect(self.show_focused_keyword)
        self.outlines = [EditorOutline(page, tabs) for page in (
            self.explorer_page, self.properties_page, self.scripts_page,
        )]
        self.refresh_search()
        self._select_lower_page(0)
        self.position()

    def position(self):
        page_width = max(0, self.tabs.width() - 2)
        page_height = max(0, self.tabs.height() - self.tabs.tabBar().height() - 2)
        nodes = self.panes.window.nodes
        nodes["explorer_hint"].setGeometry(8, 8, max(0, page_width - 16), 30)
        content_width = max(0, page_width - 16)
        nodes["files"].setGeometry(8, 42, content_width, max(0, page_height - 50))
        nodes["sidebar_hint"].setGeometry(8, max(0, page_height - 31),
                                          max(0, page_width - 16), 25)
        self.details.setGeometry(8, 8, max(0, page_width - 16), max(0, page_height - 16))
        self.builtin_title.setGeometry(8, 8, content_width, 26)
        self.builtin_scripts.setGeometry(8, 40, content_width, max(0, page_height - 50))

    def position_lower(self):
        width, height = self.panes.lower_frame.width(), self.panes.lower_frame.height()
        self.lower_stack.setGeometry(4, 4, max(0, width - 8), max(0, height - 8))
        page_width, page_height = self.lower_stack.width(), self.lower_stack.height()
        content_width = max(0, page_width - 16)
        self.search_title.setGeometry(8, 7, content_width, 27)
        self.search_input.setGeometry(8, 38, content_width, 32)
        self.search_results.setGeometry(8, 78, content_width, max(0, page_height - 86))
        self.values_title.setGeometry(8, 7, content_width, 27)
        form_top = page_height - 195
        self.saved_values.setGeometry(8, 38, content_width, max(35, form_top - 46))
        self.value_kind.setGeometry(8, form_top, content_width, 46)
        self.value_input.setGeometry(8, form_top + 52, content_width, 40)
        self.boolean_value.setGeometry(8, form_top + 52, content_width, 46)
        self.alias_input.setGeometry(8, form_top + 98, content_width, 40)
        button_width = max(0, (content_width - 6) // 2)
        self.add_value_button.setGeometry(8, form_top + 144, button_width, 46)
        self.remove_value_button.setGeometry(14 + button_width, form_top + 144,
                                             button_width, 46)
        self.saved_title.setGeometry(8, 7, content_width, 27)
        self.saved_title.ensurePolished()
        self.saved_title.setText(self.saved_title.fontMetrics().elidedText(
            self.texts("Scripts personnels"), Qt.TextElideMode.ElideRight,
            max(0, self.saved_title.contentsRect().width() - 4)))
        self.saved_filter.setGeometry(8, 37, content_width, 32)
        navigation_top = max(73, page_height - 42)
        self.saved_scripts.setGeometry(8, 73, content_width, max(0, navigation_top - 77))
        self.saved_navigation.setGeometry(8, navigation_top, content_width, 34)

    def _select_lower_page(self, index):
        self.lower_stack.setCurrentIndex(index)
        if index == 0:
            self.refresh_search()

    def refresh_values(self):
        self.saved_values.clear()
        for index, value in enumerate(load_values(self.values_path)):
            item = QListWidgetItem(f"{value.name} · {self.texts(value.kind)}")
            item.setData(Qt.ItemDataRole.UserRole, value)
            item.setToolTip(value.value)
            self.saved_values.addItem(item)
            attach_action_row(self.saved_values, item, value.name, [
                ("view", self.texts('Voir {}', value.name), "view",
                 lambda value=value: self.preview_value(value)),
                ("edit", self.texts('Modifier {}', value.name), "edit",
                 lambda index=index: self.edit_value(index)),
                ("delete", self.texts('Supprimer {}', value.name), "delete",
                 lambda index=index: self.remove_value(index)),
            ], subtitle=self.texts(value.kind))

    def _set_value_kind(self, kind):
        placeholders = {
            "Fichier": "Chemin du fichier",
            "Dossier": "Chemin du dossier",
            "Texte": "Texte",
            "Nombre": "Nombre",
        }
        self.value_input.setPlaceholderText(self.texts(placeholders.get(kind, "Valeur")))
        self.value_input.setVisible(kind != "Booléen")
        self.boolean_value.setVisible(kind == "Booléen")

    def prefill_value(self, kind, value):
        self.editing_value_row = None
        self.add_value_button.setText(self.texts("Ajouter"))
        self.tabs.setCurrentWidget(self.properties_page)
        self.value_kind.setCurrentIndex(self.value_kind.findData(kind))
        if kind == "Booléen":
            self.boolean_value.setCurrentIndex(max(0, self.boolean_value.findData(value.casefold())))
        else:
            self.value_input.setText(value)
        self.alias_input.clear()
        self.alias_input.setFocus()

    def edit_value(self, row):
        values = load_values(self.values_path)
        if not 0 <= row < len(values):
            return False
        value = values[row]
        self.tabs.setCurrentWidget(self.properties_page)
        self.editing_value_row = row
        self.value_kind.setCurrentIndex(self.value_kind.findData(value.kind))
        self.value_input.setText(value.value)
        self.boolean_value.setCurrentIndex(max(0, self.boolean_value.findData(value.value.casefold())))
        self.alias_input.setText(value.name)
        self.add_value_button.setText(self.texts("Enregistrer"))
        self.alias_input.setFocus()
        return True

    def add_value(self):
        kind = self.value_kind.currentData()
        value = (self.boolean_value.currentData() if kind == "Booléen"
                 else self.value_input.text().strip())
        if not value:
            self.panes.window.nodes["status"].setText(self.texts("Saisissez une valeur à enregistrer"))
            return False
        if kind == "Nombre":
            try:
                float(value)
            except ValueError:
                self.panes.window.nodes["status"].setText(self.texts("La valeur doit être un nombre"))
                return False
        alias = self.alias_input.text().strip() or value
        values = load_values(self.values_path)
        row = self.editing_value_row
        if row is None:
            values.append(SavedValue(alias, kind, value))
        elif 0 <= row < len(values):
            values[row] = SavedValue(alias, kind, value)
        else:
            self.editing_value_row = None
            return False
        if self._store_values(values):
            self.refresh_values()
            self.saved_values.setCurrentRow(len(values) - 1 if row is None else row)
            self.value_input.clear()
            self.alias_input.clear()
            self.editing_value_row = None
            self.add_value_button.setText(self.texts("Ajouter"))
            return True
        return False

    def remove_selected_value(self):
        row = self.saved_values.currentRow()
        self.remove_value(row)

    def remove_value(self, row):
        if row < 0:
            return
        values = load_values(self.values_path)
        if row < len(values) and self._store_values(values[:row] + values[row + 1:]):
            if self.editing_value_row == row:
                self.editing_value_row = None
                self.add_value_button.setText(self.texts("Ajouter"))
                self.value_input.clear()
                self.alias_input.clear()
            elif self.editing_value_row is not None and self.editing_value_row > row:
                self.editing_value_row -= 1
            self.refresh_values()

    def _store_values(self, values):
        try:
            save_values(self.values_path, values)
        except OSError as error:
            self.panes.window.nodes["status"].setText(self.texts('Valeurs non enregistrées : {}', error))
            return False
        return True

    def insert_selected_value(self):
        item = self.saved_values.currentItem()
        if item is None:
            return False
        return self.panes.window.ide_session.insert_saved_value(
            item.data(Qt.ItemDataRole.UserRole).script_value)

    def _select_builtin(self, item, _):
        if item is not None and item.data(Qt.ItemDataRole.UserRole).executable:
            self._show_definition(item.data(Qt.ItemDataRole.UserRole), None)

    def import_selected_builtin(self):
        item = self.builtin_scripts.currentItem()
        if item is None or not item.data(Qt.ItemDataRole.UserRole).executable:
            return False
        return self.panes.window.ide_session.insert_builtin_script(
            item.data(Qt.ItemDataRole.UserRole))

    def preview_builtin(self, verb):
        if not verb.executable:
            return None
        snippet = self.panes.window.ide_session.builtin_script_template(verb)
        dialog = create_preview_dialog(
            self.panes.window, self.texts('Aperçu du script intégré — {}', preferred_name(verb, self.language)),
            self.texts("Bloc qui sera inséré dans le script actif."),
            snippet,
            name="builtin_preview",
            notes=keyword_explanations_for_template(verb, self.catalog, snippet, texts=self.texts),
            note_name="keyword_explanations",
        )
        self.preview_dialog = dialog
        dialog.open()
        return dialog

    def preview_personal_script(self, path):
        try:
            source = path.read_text(encoding="utf-8-sig")
        except (OSError, UnicodeError) as error:
            self.panes.window.nodes["status"].setText(self.texts('Aperçu impossible : {}', error))
            return None
        dialog = create_preview_dialog(
            self.panes.window, self.texts('Aperçu du script personnel — {}', path.name),
            self.texts("Contenu du script enregistré."), source,
            name="personal_preview",
            notes=keyword_explanations_for_source(self.catalog, source, texts=self.texts),
            note_name="keyword_explanations",
        )
        self.preview_dialog = dialog
        dialog.open()
        return dialog

    def preview_value(self, value):
        dialog = create_preview_dialog(
            self.panes.window, self.texts('Aperçu de la variable — {}', value.name),
            self.texts("Valeur qui sera insérée au curseur."),
            value.script_value,
            name="value_preview",
            notes=[(self.texts("Alias"), value.name), (self.texts("Type"), self.texts(value.kind)), (self.texts("Valeur"), value.value)],
            note_name="value_explanations",
            right_title="Détails de la valeur",
        )
        self.preview_dialog = dialog
        dialog.open()
        return dialog

    def refresh_builtins(self):
        self.builtin_scripts.clear()
        for verb in self.catalog.verbs():
            if verb.origin not in {"builtin", "user-builtin", "extension"}:
                continue
            name = preferred_name(verb, self.language)
            if name is None and verb.origin == "user-builtin":
                name = verb.canonical
            if name is None:
                continue
            item = QListWidgetItem(name)
            item.setData(Qt.ItemDataRole.UserRole, verb)
            item.setData(STABILITY_ROLE, verb.stability)
            item.setData(EXECUTABLE_ROLE, verb.executable)
            item.setToolTip(localized(verb.localized_summaries, self.language, verb.summary))
            if not verb.executable:
                item.setFlags(item.flags() & ~Qt.ItemFlag.ItemIsEnabled
                              & ~Qt.ItemFlag.ItemIsSelectable)
            self.builtin_scripts.addItem(item)
            attach_action_row(self.builtin_scripts, item, name, [
                ("view", self.texts('Voir {}', name), "view",
                 lambda verb=verb: self.preview_builtin(verb)),
                ("import", self.texts('Importer {}', name), "export",
                 lambda verb=verb: self.panes.window.ide_session.insert_builtin_script(verb)),
            ], stability=verb.stability, executable=verb.executable)

    def show_focused_keyword(self):
        self._show_line_keyword(reveal=self.editor.hasFocus())

    def show_clicked_keyword(self, line):
        self._show_line_keyword(line, reveal=True)

    def note_inserted_keyword(self, position, added):
        if added <= 0:
            return
        document = self.editor.document()
        first = document.findBlock(position).blockNumber()
        end = min(position + added - 1, document.characterCount() - 1)
        last = document.findBlock(end).blockNumber()
        for line in range(last, first - 1, -1):
            found = keyword_at_cursor(self.editor, self.catalog, line)
            if found is not None:
                self._last_inserted[document] = found
                return

    def _show_line_keyword(self, line=None, *, reveal=False):
        found = keyword_at_cursor(self.editor, self.catalog, line)
        if found is None:
            found = self._last_inserted.get(self.editor.document())
        if found is None:
            return
        self._show_definition(*found)
        if reveal and self.tabs.currentWidget() is not self.properties_page:
            self.tabs.setCurrentWidget(self.properties_page)

    def _show_definition(self, verb, attribute, path=()):
        help_text = self.texts.help
        if attribute and not path:
            path = next((p for p, f in field_rows(self.catalog, verb) if f is attribute),
                        (attribute.canonical,))
        identity = (id(self.catalog), id(verb), path, self.language)
        if identity == self._shown_definition:
            return
        self._shown_definition = identity
        definition = attribute or verb
        name = preferred_name(definition, self.language) or definition.canonical
        title = f".{name}" if attribute else name
        summary = localized(definition.localized_summaries, self.language, definition.summary)
        lines = [title, "", summary or help_text("Aucune description disponible.")]
        if self.catalog.extensions and verb.origin == "extension":
            docs = self.catalog.extensions.documentation(verb, self.language, attribute.canonical if attribute else None)
            if docs:
                for key in ("help", "tutorial"):
                    if content := getattr(docs, key):
                        lines.extend(("", self.texts.get("setup", self.language, "module." + key), content))
                if not attribute:
                    lines.extend(("", " · ".join("." + (preferred_name(field, self.language) or field.canonical)
                                                  for field in verb.attributes)))
                self.details.setPlainText("\n".join(lines).strip())
                self.details.moveCursor(QTextCursor.MoveOperation.Start)
                return
        entry = self.catalog.personal_builtins.get(verb.canonical)
        if entry is not None:
            translation = entry.translation(self.language)
            if attribute is None:
                lines = [translation.name, "", translation.description, translation.help, translation.tutorial]
            elif attribute.canonical != "RETURN" and translation.argument_help:
                index = verb.attributes.index(attribute)
                lines = ["." + translation.arguments[index], "", translation.argument_help[index]]
        if attribute:
            description, type_text, syntax = field_help(attribute, path, self.language, verb, describe=help_text)
            if attribute.value_type in {"STRING", "INTEGER", "NUMBER", "ARRAY", "OBJECT",
                                        "BOOLEAN", "PATH", "FILEPATH", "FOLDERPATH"} and not attribute.children:
                declared_type = _type_description(attribute.value_type, help_text)
                if type_text != help_text("non accepté dans ce contexte"):
                    type_text = declared_type + " · " + type_text
            if entry is None and description:
                lines[-1] = description
            lines += ["", help_text("Syntaxe : ") + syntax,
                      help_text("Parent : ") + display_path(self.catalog, verb, path[:-1], self.language)]
            lines += ["", help_text("Verbe : ") + (preferred_name(verb, self.language) or verb.canonical),
                      help_text("Stabilité : ") + help_text(verb.stability),
                      help_text("Exécution : ") + (help_text("exécutable") if verb.executable else help_text("non implémentée")),
                      help_text("Obligatoire : ") + (help_text("oui") if attribute.required else help_text("non")),
                      help_text("Type attendu : ") + type_text]
            aliases = local_aliases(attribute, self.language)
            if aliases:
                lines.append(help_text("Graphies : ") + ", ".join("." + item for item in aliases))
            choices = attribute.choices
            if (verb.canonical in {"EXTRAIRE", "SEARCH"} and attribute.canonical == "TYPE"
                    or verb.origin == "builtin" and choices and (
                        not attribute.value_provider or attribute.value_type == "NUDENET_CLASS")):
                choices = self.catalog.suggested_values(verb, attribute, "", {}, self.language)
            if choices:
                lines.append(help_text("Valeurs : ") + ", ".join(choices))
            if attribute.children:
                lines.append(help_text("Sous-attributs : ") + ", ".join(
                    "." + name for child in attribute.children
                    if (name := preferred_name(child, self.language))))
        else:
            lines += ["", help_text("Origine : ") + (help_text("Personnel · Python") if entry is not None else help_text(verb.origin)),
                      help_text("Stabilité : ") + help_text(verb.stability),
                      help_text("Exécution : ") + (help_text("exécutable") if verb.executable else help_text("non implémentée")),
                      help_text("Attributs : ") + (", ".join(
                          "." + name for item in self.catalog.attributes(verb)
                          if (name := preferred_name(item, self.language))) or help_text("aucun"))]
            required = [f".{preferred_name(item, self.language) or item.canonical} "
                        f"— {_type_description(item.value_type, help_text)}"
                        for item in self.catalog.attributes(verb) if item.required]
            lines += ["", help_text("Entrées obligatoires :"), *(required or [help_text("Aucune déclarée")]),
                      help_text("Type de sortie : ") + _type_description(verb.result_type, help_text),
                      help_text("Propriétaire : ") + (verb.provider_app or verb.app),
                      help_text("Capacité : ") + (verb.capability_id or help_text("non déclarée séparément")),
                      help_text("Permissions du contrat : ") + (", ".join(verb.permissions) or help_text("non précisées")),
                      help_text("Effets déclarés (liste non exhaustive) : ")
                      + (" · ".join(help_text(effect) for effect in verb.effects) or help_text("non précisés")),
                      help_text("Les droits et les valeurs sont vérifiés pendant l'exécution."),
                      help_text("Ctrl+Maj+Entrée sur une suggestion : insérer ses champs obligatoires.")]
        heading = help_text(EXAMPLES_HEADING)
        self.details.setPlainText("\n".join((*lines, "", heading)))
        document = self.details.document()
        theme = self.panes.window.fhud_theme
        frame_format = QTextFrameFormat()
        frame_format.setBorder(1)
        frame_format.setBorderStyle(QTextFrameFormat.BorderStyle.BorderStyle_Solid)
        frame_format.setBorderBrush(QColor(theme.border_color))
        frame_format.setBackground(QColor(theme.panel).lighter(115))
        frame_format.setPadding(8)
        frame_format.setTopMargin(8)
        frame_format.setBottomMargin(8)
        for title, files in syntax_examples(self.catalog, verb, self.language, path):
            code = ["# " + example_title(title, self.texts), ""]
            for filename, source in example_files(files, self.texts, self.catalog, translate_code=False):
                if filename and len(files) > 1:
                    code.append("# " + filename)
                code.extend((source.rstrip(), ""))
            cursor = QTextCursor(document)
            cursor.movePosition(QTextCursor.MoveOperation.End)
            frame = cursor.insertFrame(frame_format)
            frame.firstCursorPosition().insertText("\n".join(code).rstrip())
        self.details.moveCursor(QTextCursor.MoveOperation.Start)
        self.details_highlighter.rehighlight()

    def refresh_search(self):
        query = self.search_input.text().strip().casefold()
        self.search_results.clear()
        if not query:
            return
        for verb in self.catalog.verbs():
            self._add_result(verb, None, query)
            self._add_attributes(verb, (), query)

    def _add_attributes(self, verb, parent, query):
        for attribute in self.catalog.attributes(verb, parent):
            self._add_result(verb, attribute, query, (*parent, attribute.canonical))
            if not attribute.recursive:
                self._add_attributes(verb, parent + (attribute.canonical,), query)

    def _add_result(self, verb, attribute, query, path=()):
        definition = attribute or verb
        name = preferred_name(definition, self.language)
        verb_name = preferred_name(verb, self.language)
        if name is None or verb_name is None:
            return
        summary = localized(definition.localized_summaries, self.language, definition.summary)
        searchable = (name, summary)
        if query and not any(query in value.casefold() for value in searchable):
            return
        label = f".{name} · {verb_name}" if attribute else name
        item = QListWidgetItem(label)
        item.setData(Qt.ItemDataRole.UserRole, (verb, attribute, path))
        item.setData(STABILITY_ROLE, verb.stability)
        item.setData(EXECUTABLE_ROLE, verb.executable)
        help_text = self.texts.help
        availability = (help_text("Exécutable") if verb.executable else help_text("Non-implémenté")) \
            if attribute is None else None
        details = [summary] if summary else []
        details.append(help_text('Stabilité : {}', help_text(verb.stability)))
        if availability:
            details.append(availability)
        item.setToolTip("\n".join(details))
        self.search_results.addItem(item)

    def _show_result(self, item, previous):
        if item is None:
            return
        self._show_definition(*item.data(Qt.ItemDataRole.UserRole))
        self.tabs.setCurrentWidget(self.properties_page)
