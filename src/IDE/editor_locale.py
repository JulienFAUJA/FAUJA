# SPDX-License-Identifier: MPL-2.0
"""Retranslate the existing editor without recreating a view or touching user data."""
from __future__ import annotations

import re
from weakref import ref

from PySide6.QtCore import QSignalBlocker
from shiboken6 import isValid

from FaujaLang import translate_script
from .saved_values import VALUE_KINDS


def _title(panel, text):
    panel.title = text
    panel.update()


def syntax_guide(texts, catalog):
    """Only marked, bundled examples are translated. The help is never executed."""
    resource = texts.help("syntax.guide")

    def rewrite(match):
        source = match[1]
        try:
            return translate_script(source, texts.language, catalog)
        except ValueError:
            return source

    return re.sub(r"(?ms)^\[\[code\]\]\n(.*?)\n\[\[/code\]\]$", rewrite, resource)


class EditorLocale:
    def __init__(self, session):
        self.session = session
        self.texts = session.texts
        self.help_window = None
        self.labels = []
        sidebar = session.panes.sidebar_catalog
        for key in ("new_file", "open_file", "save_file", "create_script", "execute", "analyze",
                    "help_syntax", "explorer_title", "explorer_hint", "diagnostics_title"):
            self.bind(session.window.nodes[key])
        for node in ("source", "output"):
            self.bind(session.window.nodes[node], text=False)
        for widget in (session.configuration_button, session.import_button, session.tab_actions,
                       session.cancel_button, session.result_options, session.expose_button):
            self.bind(widget)
        for widget in (session.panes.version_label, session.panes.editor_splitter.handle(1),
                       session.panes.horizontal.handle(1), session.panes.vertical.handle(1)):
            self.bind(widget, text=False)
        for menu in (session.actions_menu, session.configuration_button.menu(), session.result_options.menu()):
            for action in menu.actions():
                if action not in (session.language_action, session.extension_action):
                    self.bind(action)
        for widget in (sidebar.values_title, sidebar.saved_values, sidebar.value_kind, sidebar.value_input,
                       sidebar.boolean_value, sidebar.alias_input, sidebar.add_value_button, sidebar.remove_value_button,
                       sidebar.builtin_title, sidebar.builtin_scripts, sidebar.saved_title, sidebar.saved_filter,
                       sidebar.saved_scripts, sidebar.saved_previous, sidebar.saved_next, sidebar.details,
                       sidebar.search_title, sidebar.search_input, sidebar.search_results):
            self.bind(widget, text=widget not in (sidebar.value_input, sidebar.alias_input,
                                                  sidebar.saved_filter, sidebar.search_input))

    def bind(self, widget, *, text=True):
        # Bind only the original static copy, once. Never infer the key from
        # already translated text when switching between two target languages.
        fields = ["toolTip", "accessibleName", "placeholderText"]
        if text:
            fields.append("text")
        for field in fields:
            getter = getattr(widget, field, None)
            setter = getattr(widget, "set" + field[0].upper() + field[1:], None)
            if callable(getter) and setter:
                message = getter()
                if message and isinstance(message, str):
                    self.labels.append((setter, message))

    def window_opened(self, window):
        if getattr(window, "window_id", "") != "help_window":
            return
        self.help_window = ref(window)
        self.refresh_help()

    def refresh_help(self):
        window = self.help_window and self.help_window()
        if window is None or not isValid(window):
            return
        ui = self.texts
        window.setWindowTitle(ui.help("Aide · FAUJA"))
        _title(window.nodes["help_frame"], ui.help("SYNTAXE DE SCRIPT"))
        view = window.nodes["help_text"]
        view.setAccessibleName(ui.help("Aide syntaxe FAUJA"))
        guide = syntax_guide(ui, self.session.catalog)
        if guide != "syntax.guide":
            view.setPlainText(guide)

    def apply(self, *, first=False):
        session, ui = self.session, self.texts
        for setter, source in self.labels:
            setter(ui(source))
        session.language_action.setText(ui.setup("language.title") + "…")
        session.extension_action.setText(ui.setup("module.extensions"))
        _title(session.window.nodes["debug_frame"], ui("DÉBOGAGE · SORTIE"))
        session._update_expose_button()
        session._position_tab_actions()
        sidebar = session.panes.sidebar_catalog
        for i, key in enumerate(("Explorateur", "Propriétés", "Scripts")):
            sidebar.tabs.setTabText(i, ui(key))
        with QSignalBlocker(sidebar.value_kind):
            for i, kind in enumerate(VALUE_KINDS):
                sidebar.value_kind.setItemData(i, kind)
                sidebar.value_kind.setItemText(i, ui(kind))
        with QSignalBlocker(sidebar.boolean_value):
            for i, key in enumerate(("true", "false")):
                sidebar.boolean_value.setItemData(i, key)
                sidebar.boolean_value.setItemText(i, ui(key))
        sidebar._set_value_kind(sidebar.value_kind.currentData())
        if sidebar.editing_value_row is not None:
            sidebar.add_value_button.setText(ui("Enregistrer"))
        if sidebar._shown_definition is None:
            sidebar.details.setPlainText(ui.help("Placez le curseur sur un mot-clé du script."))
        sidebar._shown_definition = None
        sidebar.language = session.language
        if not first:
            sidebar.refresh_builtins()
            sidebar.refresh_search()
            sidebar.refresh_values()
            session.refresh_saved_scripts()
        sidebar.show_focused_keyword()
        from PySide6.QtWidgets import QTabBar
        for index, record in enumerate(session.documents):
            button = session.tabs.tabBar().tabButton(index, QTabBar.ButtonPosition.RightSide)
            if button is not None:
                button.setAccessibleName(ui("Fermer l'onglet"))
                button.setToolTip(ui("Fermer l'onglet"))
            if record.path is None and record.untitled_number:
                record.name = (ui("Sans titre.fja") if record.untitled_number == 1
                               else ui("Sans titre {}.fja", record.untitled_number))
            if record.default_output:
                record.output = ui("Le résultat de l'exécution apparaîtra ici.")
            if record.default_diagnostics:
                record.diagnostics = ui("Aucun diagnostic")
        if session.active.default_output:
            session.window.nodes["output"].setPlainText(session.active.output)
        if session.active.default_diagnostics:
            session.window.nodes["diagnostics"].setText(session.active.diagnostics)
        session._refresh_labels()
        status = session.window.nodes["status"]
        if first:
            if status.text() == "Prêt · Ctrl+Entrée pour exécuter":
                status.setText(ui(status.text()))
        else:
            status.setText(ui.setup("language.saved"))
        self.refresh_help()
