# SPDX-License-Identifier: MPL-2.0
"""Editable IDE configuration for resource roots and Python bindings."""

from __future__ import annotations

from .i18n import tr
from pathlib import Path

from PySide6.QtWidgets import (QDialog, QHBoxLayout, QLabel, QLineEdit,
                               QScrollArea, QVBoxLayout, QWidget)
from fhud.ui import apply_theme, create_widget

from FaujaLang.environment import IdeEnvironment, ROOT_NAMES, save_environment
from .dialogs import MODAL_THEME, choose_file


LABELS = {
    "environments": "Environnement",
    "python_imports": "Import Python",
    "examples": "Exemples",
    "user_scripts": "Scripts utilisateurs",
    "snippets": "Snippets",
    "credentials": "Identifiants et secrets",
}


class EnvironmentDialog(QDialog):
    def __init__(self, session):
        super().__init__(session.window)
        self.session = session
        self.setWindowTitle(tr(self, "Configuration de l'environnement"))
        self.resize(860, 660)
        self.setMinimumSize(700, 500)
        self.setProperty("fhudPreview", True)
        apply_theme(self, MODAL_THEME)

        main = QVBoxLayout(self)
        main.setContentsMargins(22, 18, 22, 18)
        main.setSpacing(12)
        title = create_widget("label", {"text": tr(self, "Configuration de l'environnement")}, self)
        main.addWidget(title)
        description = create_widget("label", {
            "text": tr(self, "Ces dossiers et les associations Python sont enregistrés dans le fichier local de l'IDE.")
        }, self)
        description.setWordWrap(True)
        main.addWidget(description)
        model_note = create_widget("label", {
            "text": tr(self, "Modèle BODY_POSE : géré automatiquement dans l'environnement BodyPoseReco. "
                    "Les scripts demandent les droits via SoftHUB et ne contiennent aucun chemin de modèle.")
        }, self)
        model_note.setWordWrap(True)
        main.addWidget(model_note)

        scroll = QScrollArea(self)
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QScrollArea.Shape.NoFrame)
        body = QWidget(scroll)
        self.body_layout = QVBoxLayout(body)
        self.body_layout.setSpacing(10)
        scroll.setWidget(body)
        main.addWidget(scroll, 1)

        self.roots: dict[str, QLineEdit] = {}
        for name in ROOT_NAMES:
            self._add_root(name)
        self.body_layout.addWidget(create_widget("label", {
            "text": tr(self, "Environnement de chaque fonctionnalité Python")
        }, body))
        self.body_layout.addWidget(create_widget("label", {
            "text": tr(self, "Chemins relatifs aux dossiers Import Python et Environnement. "
                    "Une association s'applique à tous les appels de ce module.")
        }, body))
        self.binding_rows: list[tuple[QWidget, QLineEdit, QLineEdit]] = []
        self.bindings_layout = QVBoxLayout()
        self.body_layout.addLayout(self.bindings_layout)
        for module, environment in sorted(session.environment_config.python_bindings.items()):
            self.add_binding(module, environment)
        add_binding = create_widget("icon_button_outline", {
            "text": tr(self, "Ajouter une association"), "symbol": "new",
            "accessible_name": tr(self, "Associer un module Python à un environnement"),
        }, body)
        add_binding.clicked.connect(lambda: self.add_binding("", ""))
        self.body_layout.addWidget(add_binding)
        self.body_layout.addStretch()

        self.feedback = create_widget("label", {"text": session.environment_error or ""}, self)
        self.feedback.setWordWrap(True)
        main.addWidget(self.feedback)
        actions = QHBoxLayout()
        actions.addStretch()
        cancel = create_widget("icon_button_outline", {
            "text": tr(self, "Annuler"), "symbol": "close", "accessible_name": tr(self, "Annuler la configuration"),
        }, self)
        save = create_widget("icon_button_outline_green", {
            "text": tr(self, "Enregistrer"), "symbol": "export", "accessible_name": tr(self, "Enregistrer la configuration"),
        }, self)
        cancel.clicked.connect(self.reject)
        save.clicked.connect(self.save)
        actions.addWidget(cancel)
        actions.addWidget(save)
        main.addLayout(actions)

    def _add_root(self, name: str):
        row = QWidget(self)
        layout = QHBoxLayout(row)
        layout.setContentsMargins(0, 0, 0, 0)
        label = create_widget("label", {"text": tr(self, LABELS[name])}, row)
        label.setMinimumWidth(165)
        edit = create_widget("line_edit", {
            "text": self.session.environment_config.roots[name],
            "accessible_name": tr(self, 'Dossier racine {}', tr(self, LABELS[name])),
        }, row)
        browse = create_widget("icon_button_outline", {
            "text": tr(self, "Parcourir"), "symbol": "folder",
            "accessible_name": tr(self, 'Choisir le dossier {}', tr(self, LABELS[name])),
        }, row)
        browse.clicked.connect(lambda: self._browse(edit, name))
        layout.addWidget(label)
        layout.addWidget(edit, 1)
        layout.addWidget(browse)
        self.body_layout.addWidget(row)
        self.roots[name] = edit

    def _browse(self, edit: QLineEdit, name: str):
        current = Path(edit.text()).expanduser()
        directory = current if current.is_dir() else current.parent
        if not directory.is_dir():
            directory = Path.home()
        selected = choose_file(self, tr(self, 'Choisir {}', tr(self, LABELS[name])), directory, "directory")
        if selected is not None:
            edit.setText(str(selected.resolve()))

    def add_binding(self, module: str, environment: str):
        row = QWidget(self)
        layout = QHBoxLayout(row)
        layout.setContentsMargins(0, 0, 0, 0)
        module_edit = create_widget("line_edit", {
            "text": module, "placeholder": "module.py", "accessible_name": tr(self, "Module Python relatif"),
        }, row)
        environment_edit = create_widget("line_edit", {
            "text": environment, "placeholder": tr(self, "nom du venv"),
            "accessible_name": tr(self, "Environnement Python relatif"),
        }, row)
        remove = create_widget("icon_button_outline", {
            "text": tr(self, "Retirer"), "symbol": "close", "accessible_name": tr(self, "Retirer cette association"),
        }, row)
        remove.clicked.connect(lambda: self._remove_binding(row))
        layout.addWidget(module_edit, 2)
        layout.addWidget(environment_edit, 2)
        layout.addWidget(remove)
        self.bindings_layout.addWidget(row)
        self.binding_rows.append((row, module_edit, environment_edit))

    def _remove_binding(self, row):
        self.binding_rows = [item for item in self.binding_rows if item[0] is not row]
        row.setParent(None)
        row.deleteLater()

    def save(self):
        try:
            roots = {name: edit.text().strip() for name, edit in self.roots.items()}
            bindings = {}
            for _row, module, environment in self.binding_rows:
                key, target = module.text().strip(), environment.text().strip()
                if not key and not target:
                    continue
                if key in bindings:
                    raise ValueError(tr(self, 'Module associé deux fois : {}', key))
                bindings[key] = target
            config = IdeEnvironment(roots, bindings)
            for module, environment in bindings.items():
                module_path = config.root("python_imports") / module
                if not module_path.is_file():
                    raise ValueError(tr(self, 'Module Python introuvable : {}', module))
                from FaujaLang.python_runtime import resolve_venv_interpreter
                resolve_venv_interpreter(str(config.root("environments") / environment))
            save_environment(config, self.session.environment_path)
        except (OSError, ValueError, KeyError) as error:
            self.feedback.setText(str(error))
            return
        self.session.apply_environment(config)
        self.accept()
