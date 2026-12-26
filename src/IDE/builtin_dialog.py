# SPDX-License-Identifier: MPL-2.0
"""FHUD editor for the personal Python keyword profile."""

from .i18n import tr
from dataclasses import replace
import sqlite3

from PySide6.QtCore import QTimer, Qt
from PySide6.QtWidgets import QFormLayout, QHBoxLayout, QVBoxLayout, QWidget
from fhud.ui import apply_theme, create_widget
from fhud.ui.theme import load_project_theme

from FaujaLang.languages import LANGUAGES
from .module_labels import label
from FaujaLang.personal_builtins import Translation, inspect_source, new_builtin


class BuiltinEditor:
    def __init__(self, session, parent):
        self.session = session
        self.entries = session.builtin_profile.entries()
        self.entry = None
        self.parameters = ()
        self.drafts = {}
        self.argument_inputs = {}
        self.language = session.language
        self.dialog = create_widget("dialog_separated", {
            "title": tr(self.session.window, "Créer un mot-clé Python"), "message": "", "details": "", "buttons": [],
        }, parent)
        self.dialog.setWindowTitle("FAUJA")
        self.dialog.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose, False)
        self.dialog.setMinimumSize(620, 520)
        self.dialog.resize(860, 760)
        self.dialog.setObjectName("fauja_builtin_editor")

        host = QWidget(self.dialog)
        body = QVBoxLayout(host)
        scroll = create_widget("scroll", {}, host)
        scroll.setWidgetResizable(True)
        fields = QWidget(scroll)
        form = QFormLayout(fields)
        form.setFieldGrowthPolicy(QFormLayout.FieldGrowthPolicy.AllNonFixedFieldsGrow)
        self.selector = create_widget("combo", {
            "items": [tr(self.session.window, "Nouveau mot-clé"), *(entry.translations[0].name for entry in self.entries)],
            "accessible_name": tr(self.session.window, "Mot-clé à créer ou modifier"),
        }, fields)
        form.addRow(self.label(tr(self.session.window, "Fiche"), fields), self.selector)
        self.source = create_widget("text_edit", {
            "placeholder": tr(self.session.window, 'def encadrer(texte, bord="*"):\n    return bord + texte + bord'),
            "accessible_name": tr(self.session.window, "Fonction Python"),
        }, fields)
        self.source.setObjectName("builtin_python_source")
        self.source.setMinimumHeight(125)
        self.source.setMaximumHeight(145)
        self.source.setTabChangesFocus(True)
        form.addRow(self.label(tr(self.session.window, "Fonction Python"), fields), self.source)
        self.function = self.label(tr(self.session.window, "Collez une fonction Python."), fields)
        form.addRow(self.label(tr(self.session.window, "Nom Python"), fields), self.function)
        self.languages = create_widget("combo", {
            "items": list(LANGUAGES.values()), "current_index": tuple(LANGUAGES).index(self.language),
            "accessible_name": tr(self.session.window, "Langue des noms et de l’aide"),
        }, fields)
        form.addRow(self.label(tr(self.session.window, "Langue de saisie"), fields), self.languages)
        self.name = self.line(tr(self.session.window, "Nom du builtin"), fields)
        self.name.setObjectName("builtin_keyword_name")
        form.addRow(self.label(tr(self.session.window, "Mot-clé FAUJA"), fields), self.name)
        rows = QWidget(fields)
        self.argument_form = QFormLayout(rows)
        self.argument_form.setContentsMargins(0, 0, 0, 0)
        form.addRow(rows)
        self.description = self.line(tr(self.session.window, "Description courte"), fields)
        form.addRow(self.label(tr(self.session.window, "Description"), fields), self.description)
        self.help = create_widget("text_edit", {"accessible_name": tr(self.session.window, "Aide du mot-clé")}, fields)
        self.help.setMaximumHeight(85)
        self.help.setTabChangesFocus(True)
        form.addRow(self.label(tr(self.session.window, "Aide"), fields), self.help)
        tutorial = label(getattr(session, "texts", session.language), "tutorial")
        self.tutorial = create_widget("text_edit", {"accessible_name": tutorial}, fields)
        self.tutorial.setMaximumHeight(92)
        self.tutorial.setTabChangesFocus(True)
        form.addRow(self.label(tutorial, fields), self.tutorial)
        self.environment = self.line(tr(self.session.window, "Dossier du venv Python"), fields)
        self.environment.setPlaceholderText(tr(self.session.window, "Vide pour utiliser le Python de FAUJA"))
        form.addRow(self.label(tr(self.session.window, "Venv Python"), fields), self.environment)
        scroll.setWidget(fields)
        body.addWidget(scroll, 1)

        self.status = self.label(tr(self.session.window, "Le code Python s’exécute lors d’un appel du mot-clé."), host)
        body.addWidget(self.status)
        actions = QHBoxLayout()
        actions.addStretch()
        cancel = create_widget("button", {"text": tr(self.session.window, "Annuler")}, host)
        self.cancel_button = cancel
        save = create_widget("button", {"text": tr(self.session.window, "Enregistrer"), "variant": "primary"}, host)
        save.setObjectName("builtin_save")
        save.setEnabled(False)
        self.save_button = save
        for button in (cancel, save):
            actions.addWidget(button)
        body.addLayout(actions)
        self.dialog.body.addWidget(host, 1)
        apply_theme(self.dialog, getattr(parent, "_fhud_theme", None) or load_project_theme(__file__))

        self.timer = QTimer(self.dialog)
        self.timer.setSingleShot(True)
        self.timer.setInterval(200)
        self.timer.timeout.connect(self.analyze)
        self.source.textChanged.connect(self.source_changed)
        self.selector.currentIndexChanged.connect(self.select_entry)
        self.languages.currentIndexChanged.connect(self.change_language)
        cancel.clicked.connect(self.dialog.reject)
        save.clicked.connect(self.save)

    @staticmethod
    def label(text, parent):
        widget = create_widget("label", {"text": text}, parent)
        widget.setTextFormat(Qt.TextFormat.PlainText)
        widget.setWordWrap(True)
        return widget

    @staticmethod
    def line(label, parent):
        return create_widget("line_edit", {"accessible_name": label}, parent)

    def source_changed(self):
        self.save_button.setEnabled(False)
        self.timer.start()

    def remember_language(self):
        self.drafts[self.language] = (
            self.name.text(), self.description.text(), self.help.toPlainText(), self.tutorial.toPlainText(),
            {name: (field.text(), help_field.text())
             for name, (field, help_field) in self.argument_inputs.items()},
        )

    def show_language(self):
        name, description, help_text, tutorial, arguments = self.drafts.get(self.language, ("", "", "", "", {}))
        self.name.setText(name)
        self.description.setText(description)
        self.help.setPlainText(help_text)
        self.tutorial.setPlainText(tutorial)
        for key, (field, help_field) in self.argument_inputs.items():
            spelling, description = arguments.get(key, (key.upper(), ""))
            field.setText(spelling)
            help_field.setText(description)

    def change_language(self, index):
        self.remember_language()
        self.language = tuple(LANGUAGES)[index]
        self.show_language()

    def select_entry(self, index):
        self.entry = self.entries[index - 1] if index else None
        self.drafts.clear()
        self.argument_inputs.clear()
        self.source.setReadOnly(self.entry is not None)
        self.environment.setReadOnly(self.entry is not None)
        self.environment.setText(self.entry.interpreter if self.entry else "")
        self.source.setPlainText(self.entry.source if self.entry else "")
        if self.entry:
            _, parameters = inspect_source(self.entry.source)
            for item in self.entry.translations:
                descriptions = item.argument_help or ("",) * len(parameters)
                self.drafts[item.language] = (item.name, item.description, item.help, item.tutorial, {
                    parameter.name: (spelling, description) for parameter, spelling, description
                    in zip(parameters, item.arguments, descriptions)
                })
            self.language = self.entry.translations[0].language
            self.languages.blockSignals(True)
            self.languages.setCurrentIndex(tuple(LANGUAGES).index(self.language))
            self.languages.blockSignals(False)
        self.analyze(remember=False)

    def analyze(self, remember=True):
        self.timer.stop()
        if remember:
            self.remember_language()
        try:
            name, self.parameters = inspect_source(self.source.toPlainText())
        except ValueError as error:
            self.parameters = ()
            self.function.setText(tr(self.session.window, "Fonction à renseigner"))
            self.status.setText(str(error))
            self.save_button.setEnabled(False)
        else:
            self.function.setText(name)
            self.status.setText(tr(self.session.window, "Renseignez les noms FAUJA puis enregistrez. Le code s’exécute lors d’un appel."))
            self.save_button.setEnabled(True)
        while self.argument_form.rowCount():
            self.argument_form.removeRow(0)
        self.argument_inputs = {}
        for parameter in self.parameters:
            row = QWidget(self.dialog)
            layout = QHBoxLayout(row)
            layout.setContentsMargins(0, 0, 0, 0)
            field = self.line(tr(self.session.window, 'Attribut FAUJA de {}', parameter.name), row)
            field.setPlaceholderText(tr(self.session.window, "Nom d’attribut"))
            help_field = self.line(tr(self.session.window, 'Description de {}', parameter.name), row)
            help_field.setPlaceholderText(tr(self.session.window, "Description"))
            layout.addWidget(field)
            layout.addWidget(help_field)
            suffix = tr(self.session.window, "requis") if parameter.required else tr(self.session.window, "facultatif")
            self.argument_form.addRow(self.label(f"{parameter.name} · {suffix}", row), row)
            self.argument_inputs[parameter.name] = field, help_field
        self.show_language()
        tab_order = [self.selector, self.source, self.languages, self.name]
        tab_order.extend(field for pair in self.argument_inputs.values() for field in pair)
        tab_order.extend((self.description, self.help, self.tutorial, self.environment, self.cancel_button, self.save_button))
        for before, after in zip(tab_order, tab_order[1:]):
            QWidget.setTabOrder(before, after)
        apply_theme(self.dialog, self.dialog._fhud_theme)

    def save(self):
        if not self.name.text().strip():
            self.status.setText(tr(self.session.window, "Saisissez le nom du mot-clé dans cette langue."))
            self.name.setFocus()
            return
        self.remember_language()
        translations = []
        order = tuple(self.drafts)
        if self.entry is not None:
            primary = self.entry.translations[0].language
            order = (primary, *(code for code in order if code != primary))
        for language in order:
            name, description, help_text, tutorial, arguments = self.drafts[language]
            if name.strip():
                values = [arguments.get(parameter.name, ("", "")) for parameter in self.parameters]
                translations.append(Translation(language, name, tuple(field for field, _ in values),
                                                description, help_text, tuple(help for _, help in values), tutorial))
        try:
            entry = (replace(self.entry, translations=tuple(translations)) if self.entry else
                     new_builtin(self.source.toPlainText(), translations, self.environment.text()))
            self.session.builtin_profile.save(entry)
        except (ValueError, OSError, sqlite3.Error) as error:
            self.status.setText(str(error))
            return
        self.dialog.accept()
