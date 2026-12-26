# SPDX-License-Identifier: MPL-2.0
"""One language for FAUJA. Show community-only menu packs when installed."""
from PySide6.QtCore import QSignalBlocker, QUrl
from PySide6.QtGui import QDesktopServices

from .i18n import Translations
from FaujaLang.languages import LANGUAGES, language_label
from .module_dialog import _button, _combo, _dialog, _label, _row, _theme


def language_dialog(session):
    translations = session.texts
    t = translations.setup
    dialog, layout = _dialog(session.window, "editor_languages", t("language.title"), (735, 465))
    dialog.setModal(True)
    titles = _row(layout)
    titles.addWidget(_label(t("language.content")), 1)
    custom = _label(t("language.ui"))
    titles.addWidget(custom, 1)
    columns = _row(layout)
    content = _combo(columns, t("language.content"), "script_language")
    interface = _combo(columns, t("language.ui"), "interface_language")
    for code in LANGUAGES:
        content.addItem(language_label(code, t("community.partial_translation")), code)
    content.setCurrentIndex(content.findData(session.language))
    layout.addWidget(_label(t("language.auto_note")))
    layout.addSpacing(8)
    layout.addWidget(_label(t("language.translation_note")))
    status = _label()
    status.setObjectName("translation_status")
    layout.addWidget(status)
    layout.addStretch()

    def auto(*_):
        code = content.currentData()
        name = LANGUAGES.get(code, "")
        interface.setItemText(0, f'{t("language.auto")} · {name}')

    def choices(preferred):
        with QSignalBlocker(interface):
            interface.clear()
            interface.addItem(t("language.auto"), "")
            visible = bool(translations.extra_interfaces)
            interface.setVisible(visible)
            custom.setVisible(visible)
            for code, name in translations.extra_interfaces.items():
                interface.addItem(name, code)
            interface.setCurrentIndex(max(0, interface.findData(preferred)))
            auto()

    def report(default=""):
        if not translations.issues:
            status.setText(default)
            status.setToolTip("")
            return
        notes = []
        for problem in translations.issues:
            filename = f"{problem.file.parent.name}/{problem.file.name}"
            reason = t("language." + problem.reason)
            detail = ", ".join(problem.keys[:2])[:110]
            notes.append(f"{filename} · {reason} ({len(problem.keys)}) · {detail}")
        status.setText(t("language.status") + "\n" + "\n".join(notes[:2]))
        status.setToolTip("\n".join(notes))

    def open_folder():
        try:
            path = translations.prepare_folder()
            if not QDesktopServices.openUrl(QUrl.fromLocalFile(str(path))):
                status.setText(str(path))
        except (OSError, ValueError) as error:
            status.setText(str(error))

    def reload_files():
        nonlocal translations
        preferred = interface.currentData()
        # Preview new packs and validation messages without modifying a running session on Cancel.
        translations = Translations(session.language_path.parent, content.currentData(), preferred)
        choices(preferred)
        report(t("language.loaded"))

    def commit():
        try:
            session.change_languages(content.currentData(), interface.currentData(),
                                     reload_files=translations is not session.texts)
        except (OSError, ValueError) as error:
            status.setText(str(error))
            return
        dialog.accept()

    choices(translations.preference)
    # Picking a language always leaves the personal preview mode.
    content.currentIndexChanged.connect(lambda _: choices(""))
    report()
    actions = _row(layout)
    # Construct the primary action first to retain the original keyboard behaviour.
    apply = _button(actions, t("module.apply"), commit, True)
    apply.setObjectName("language_apply")
    actions.removeWidget(apply)
    _button(actions, t("language.folder"), open_folder).setObjectName("translations_folder")
    _button(actions, t("language.reload"), reload_files).setObjectName("translations_reload")
    actions.addStretch()
    actions.addWidget(apply)
    _theme(dialog, session.window)
    return dialog
