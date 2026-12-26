# SPDX-License-Identifier: MPL-2.0
"""Named credentials editor; never displays stored values."""

from __future__ import annotations

from .i18n import tr
from PySide6.QtWidgets import QDialog, QHBoxLayout, QLineEdit, QVBoxLayout
from fhud.ui import apply_theme, create_widget

from FaujaLang.credentials import CredentialCatalog
from .dialogs import MODAL_THEME


class CredentialsDialog(QDialog):
    def __init__(self, session, *, vault=None):
        super().__init__(session.window)
        self.catalog = CredentialCatalog(session.environment_config.root("credentials"), vault)
        self.setWindowTitle(tr(self, "Identifiants et secrets"))
        self.resize(620, 480)
        apply_theme(self, MODAL_THEME)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.addWidget(create_widget("label", {"text": tr(self, "Identifiants et secrets")}, self))
        explanation = create_widget("label", {
            "text": tr(self, "Le dossier configuré contient les noms et les valeurs chiffrées pour votre compte Windows.")
        }, self)
        explanation.setWordWrap(True)
        layout.addWidget(explanation)
        self.listing = create_widget("list_widget_linear", {
            "items": [], "accessible_name": tr(self, "Noms des secrets enregistrés"),
        }, self)
        layout.addWidget(self.listing, 1)
        self.name = create_widget("line_edit", {
            "placeholder": tr(self, "NOM_DU_SECRET"), "accessible_name": tr(self, "Nom du secret"),
        }, self)
        self.value = create_widget("line_edit", {
            "placeholder": tr(self, "Valeur à enregistrer"), "accessible_name": tr(self, "Valeur secrète"),
        }, self)
        self.value.setEchoMode(QLineEdit.EchoMode.Password)
        layout.addWidget(self.name)
        layout.addWidget(self.value)
        self.feedback = create_widget("label", {"text": ""}, self)
        self.feedback.setWordWrap(True)
        layout.addWidget(self.feedback)
        buttons = QHBoxLayout()
        add = create_widget("icon_button_outline_green", {
            "text": tr(self, "Enregistrer"), "symbol": "export", "accessible_name": tr(self, "Enregistrer le secret"),
        }, self)
        remove = create_widget("icon_button_outline", {
            "text": tr(self, "Supprimer"), "symbol": "close", "accessible_name": tr(self, "Supprimer le secret sélectionné"),
        }, self)
        close = create_widget("icon_button_outline", {
            "text": tr(self, "Fermer"), "symbol": "close", "accessible_name": tr(self, "Fermer les secrets"),
        }, self)
        add.clicked.connect(self._save)
        remove.clicked.connect(self._remove)
        close.clicked.connect(self.accept)
        buttons.addWidget(add)
        buttons.addWidget(remove)
        buttons.addStretch()
        buttons.addWidget(close)
        layout.addLayout(buttons)
        self.refresh()

    def refresh(self):
        try:
            names = self.catalog.names()
        except (OSError, ValueError) as error:
            self.feedback.setText(str(error))
            return
        self.listing.clear()
        self.listing.addItems(names)

    def _save(self):
        try:
            self.catalog.put(self.name.text().strip(), self.value.text())
        except (OSError, ValueError, RuntimeError) as error:
            self.feedback.setText(str(error))
            return
        self.value.clear()
        self.name.clear()
        self.feedback.setText(tr(self, "Secret enregistré et chiffré"))
        self.refresh()

    def _remove(self):
        item = self.listing.currentItem()
        if item is None:
            return
        try:
            self.catalog.delete(item.text())
        except (OSError, ValueError, RuntimeError) as error:
            self.feedback.setText(str(error))
            return
        self.feedback.setText(tr(self, "Secret supprimé"))
        self.refresh()
