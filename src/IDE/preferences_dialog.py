# SPDX-License-Identifier: MPL-2.0
"""User-editable defaults for the IDE layout and file mosaic."""
from .i18n import tr
from dataclasses import asdict
from PySide6.QtWidgets import QDialog, QFormLayout, QHBoxLayout, QVBoxLayout
from fhud.ui import apply_theme, create_widget
from fhud.ui.theme import load_project_theme
from .preferences import IdePreferences, RANGES, save_preferences


LABELS = {
    "debugger_height": "Hauteur initiale du débogueur (px)",
    "preview_width": "Largeur initiale de l’aperçu splité (px)",
    "sidebar_width": "Largeur initiale du panneau gauche (px)",
    "thumbnail_min": "Taille minimale des miniatures (px)",
    "thumbnail_max": "Taille maximale des miniatures (px)",
    "thumbnail_initial": "Taille initiale des miniatures (px)",
    "page_size": "Nombre de fichiers par page",
}


class PreferencesDialog(QDialog):
    def __init__(self, session):
        super().__init__(session.window)
        self.session = session
        self.setWindowTitle(tr(self, "Affichage de l’IDE"))
        self.setProperty("fhudPreview", True)
        apply_theme(self, load_project_theme(__file__))
        self.resize(740, 560)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(28, 24, 28, 24)
        layout.setSpacing(16)
        layout.addWidget(create_widget("label", {"text": tr(self, "Valeurs par défaut de l’IDE")}, self))
        note = create_widget("label", {"text": tr(self, "Ces valeurs sont enregistrées pour les prochains lancements. "
                              "Enregistrer les applique aussi aux vues ouvertes. Les dimensions s’adaptent à la place disponible.")}, self)
        note.setWordWrap(True)
        layout.addWidget(note)
        form = QFormLayout()
        form.setSpacing(12)
        self.inputs = {}
        for name, label in LABELS.items():
            label = tr(self, label)
            low, high = RANGES[name]
            editor = create_widget("spinbox", {"minimum": low, "maximum": high,
                                   "value": getattr(session.preferences, name), "accessible_name": label}, self)
            editor.setMaximumWidth(220)
            heading = create_widget("label", {"text": label}, self)
            heading.setWordWrap(False)
            heading.setMinimumWidth(360)
            form.addRow(heading, editor)
            self.inputs[name] = editor
        layout.addLayout(form)
        self.feedback = create_widget("label", {"text": session.preferences_error}, self)
        self.feedback.setText(session.preferences_error)
        self.feedback.setWordWrap(True)
        layout.addWidget(self.feedback)
        layout.addStretch()
        actions = QHBoxLayout()
        self.reset_button = create_widget("button", {"text": tr(self, "Réinitialiser")}, self)
        self.cancel_button = create_widget("button", {"text": tr(self, "Annuler")}, self)
        self.save_button = create_widget("button", {"text": tr(self, "Enregistrer"), "variant": "primary"}, self)
        self.reset_button.clicked.connect(self.reset_defaults)
        self.cancel_button.clicked.connect(self.reject)
        self.save_button.clicked.connect(self.save)
        actions.addWidget(self.reset_button)
        actions.addStretch()
        actions.addWidget(self.cancel_button)
        actions.addWidget(self.save_button)
        layout.addLayout(actions)

    def reset_defaults(self):
        for name, value in asdict(IdePreferences()).items():
            self.inputs[name].setValue(value)
        self.feedback.setText("")

    def save(self):
        try:
            value = IdePreferences(**{name: editor.value() for name, editor in self.inputs.items()})
            save_preferences(value, self.session.preferences_path)
        except (OSError, ValueError, TypeError) as error:
            self.feedback.setText(str(error))
            return
        self.session.apply_preferences(value)
        self.accept()
