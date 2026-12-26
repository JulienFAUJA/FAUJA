# SPDX-License-Identifier: MPL-2.0
"""Réglage FHUD du raccourci d'activation Windows."""
from .i18n import tr
from fhud.ui import apply_theme, create_widget
from fhud.ui.theme import load_project_theme


def activation_dialog(session):
    binding = getattr(session, "activation_hotkey", None)
    dialog = create_widget("dialog_separated", {
        "title": tr(session.window, "Raccourci Windows"),
        "message": tr(session.window, "Réactiver FAUJA depuis un autre logiciel, sans exécuter de script. "
                   "Exemple : Ctrl+Alt+F. Champ vide : désactivé. FAUJA doit rester ouvert."),
        "details": "",
        "buttons": [{"id": "cancel", "text": tr(session.window, "Annuler"), "role": "reject"},
                    {"id": "save", "text": tr(session.window, "Enregistrer"), "role": "action"}],
    }, session.window)
    dialog.setWindowTitle(tr(session.window, "Raccourci Windows"))
    dialog.resize(700, 400)
    dialog.hotkey_input = create_widget("line_edit", {
        "text": binding.sequence if binding else "",
        "accessible_name": tr(session.window, "Raccourci global d'activation"),
    }, dialog)
    dialog.feedback = create_widget("label", {"text": ""}, dialog)
    dialog.feedback.setWordWrap(True)
    dialog.body.insertWidget(7, dialog.hotkey_input)
    dialog.body.insertWidget(8, dialog.feedback)
    def clicked(identifier):
        if identifier != "save":
            return
        if binding is None:
            dialog.feedback.setText(tr(session.window, "Le raccourci est disponible dans l'application de bureau lancée normalement"))
            return
        try:
            binding.save(dialog.hotkey_input.text(), session.environment_path.with_name("ide-activation.json"))
        except (OSError, ValueError, RuntimeError) as error:
            dialog.feedback.setText(tr(session.window, 'Raccourci non enregistré : {}', error))
            return
        session.window.nodes["status"].setText(
            tr(session.window, 'Activation Windows : {}', binding.sequence or tr(session.window, "désactivée")))
        dialog.accept()
    dialog.button_clicked.connect(clicked)
    apply_theme(dialog, load_project_theme(__file__))
    return dialog
