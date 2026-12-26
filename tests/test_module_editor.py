# SPDX-License-Identifier: MPL-2.0
"""Walk through the actual FHUD controls with a disposable user profile."""
from PySide6.QtWidgets import QDialog, QVBoxLayout, QWidget
import pytest

from FaujaLang.extensions import ExtensionStore
from FaujaLang.languages import LANGUAGES
from FaujaLang.module_texts import MODULE, Text, verb_target
from IDE.module_dialog import ModuleEditor, ModulePanel, NewModule
from IDE.module_labels import LABELS


def test_new_module_opens_at_missing_fields_and_preserves_input(qtbot, tmp_path):
    parent = QWidget()
    qtbot.addWidget(parent)
    store = ExtensionStore(tmp_path)
    form = NewModule(parent, store, "FR")
    form.dialog.show()
    assert not form.next.isEnabled()
    fields = {"id": "NOTES", "verb": "GREET", "attrs": "who, when", "variant": "Greeting"}
    for key, value in fields.items():
        form.fields[key].setText(value)
    form.next.click()
    assert form.dialog.result() and form.module and not store.root.exists()
    editor = ModuleEditor(parent, store, form.module, "FR")
    editor.dialog.show()
    assert editor.current == (MODULE, "FR")
    assert editor.save_button.text() == "Garder le brouillon"
    editor.inputs[0].setText("Salutations")
    editor.inputs[1].setText("Pour commencer.")
    editor.inputs[2].setPlainText("Une aide.")
    editor.inputs[3].setPlainText("Un exemple.")
    editor.jump.click()
    assert editor.current == (verb_target("GREET"), "FR")
    editor.inputs[0].setText("SALUER")
    editor.inputs[3].setPlainText('SALUER:\n    .QUI: "Camille"')
    editor.languages.setCurrentIndex(editor.languages.findData("JA"))
    assert editor.inputs[3].toPlainText() == ""
    assert "Camille" in editor.reference.toPlainText()
    editor.inputs[0].setText("挨 拶")
    editor.save_button.click()
    assert not store.root.exists() and not editor.dialog.result()
    editor.inputs[0].setText("挨拶")
    editor.save_button.click()
    assert editor.dialog.result() and not store.active()
    mod = store.describe("NOTES")
    assert mod.texts.get(verb_target("GREET"), "JA").label == "挨拶"
    assert mod.texts.get(verb_target("GREET"), "FR").label == "SALUER"
    assert mod.texts.get(MODULE, "FR").tutorial == "Un exemple."
    assert mod.texts.get(MODULE, "EN").tutorial == ""
    reopen = ModuleEditor(parent, store, mod, "FR")
    assert reopen.current == (verb_target("GREET"), "FR")
    reopen.inputs[0].setText("MODIF")
    reopen.dialog.reject()
    assert store.describe("NOTES") == mod


@pytest.mark.parametrize("language", LANGUAGES)
def test_editor_all_languages_and_completed_status(qtbot, tmp_path, language):
    parent = QWidget()
    qtbot.addWidget(parent)
    store = ExtensionStore(tmp_path)
    draft = store.draft("NOTES", "GREET")
    editor = ModuleEditor(parent, store, draft, language)
    assert editor.languages.currentData() == language
    assert all(items[language].strip() for items in LABELS.values())
    for i, lang in enumerate(LANGUAGES):
        editor.languages.setCurrentIndex(i)
        for j in range(len(draft.texts.targets)):
            editor.selector.setCurrentIndex(j)
            editor.inputs[0].setText(("GREET_" if j else "Hello ") + lang)
            editor.inputs[1].setText("Short")
            editor.inputs[2].setPlainText("Long")
            editor.inputs[3].setPlainText("Step one\nStep two")
    assert not editor.jump.isEnabled()
    assert editor.save_button.text() == LABELS["save"][language]
    editor.save_button.click()
    assert editor.dialog.result()
    assert not list(store.describe("NOTES").texts.gaps())


def test_incomplete_activation_prompts_for_texts_before_any_approval(qtbot, tmp_path, monkeypatch):
    parent = QDialog()
    qtbot.addWidget(parent)
    store = ExtensionStore(tmp_path)
    mod = store.save_texts(store.draft("HELLO", "GREET"), {(MODULE, "FR"): Text("Bonjour")})
    panel = ModulePanel(parent, QVBoxLayout(parent), store, "FR")
    requests = []
    monkeypatch.setattr("IDE.module_dialog.confirm", lambda *args: requests.append(args[-1]) or True)
    monkeypatch.setattr(panel, "translate", lambda: requests.append("editor"))
    panel.toggle.click()
    assert "traductions" in requests[0] and requests[1] == "editor"
    assert not store.active()
    answers = iter([False, True])
    monkeypatch.setattr("IDE.module_dialog.confirm", lambda *args: next(answers))
    panel.toggle.click()
    assert store.active()[mod.id] == mod
    panel.toggle.click()
    assert not store.active()


def test_example_can_be_reviewed_then_saved_without_running_it(qtbot, tmp_path):
    parent = QWidget()
    qtbot.addWidget(parent)
    store = ExtensionStore(tmp_path)
    form = NewModule(parent, store, "NL")
    form.example.click()
    assert form.module.id == "FRAMES"
    assert not store.root.exists()
    editor = ModuleEditor(parent, store, form.module, "NL")
    assert editor.inputs[0].text() == "Blokhaken"
    assert not editor.jump.isEnabled()
    editor.save_button.click()
    assert not store.active()
    assert not store.has_example()
    assert not hasattr(NewModule(parent, store, "NL"), "example")


def test_reference_languages_can_be_saved_while_others_are_pending(qtbot, tmp_path):
    parent = QWidget()
    qtbot.addWidget(parent)
    store = ExtensionStore(tmp_path)
    draft = store.example_draft()
    editor = ModuleEditor(parent, store, draft, "FR")
    editor.languages.setCurrentIndex(editor.languages.findData("SV"))
    editor.inputs[3].clear()
    assert editor.prompt.text() == LABELS["optional"]["FR"]
    assert editor.save_button.text() == LABELS["save"]["FR"]
    editor.jump.click()
    assert editor.current == (MODULE, "SV")
    editor.save_button.click()
    module = store.describe("FRAMES")
    assert module.texts.reference_complete()
    assert list(module.texts.gaps()) == [(MODULE, "SV", "tutorial")]


def test_language_switch_ignores_stale_menu_choice_and_reloads_personal_file(qtbot, tmp_path):
    import json
    from PySide6.QtWidgets import QAbstractButton, QComboBox
    from IDE.controller import analyze_from_editor
    from IDE.language import language_settings
    from IDE.session import IdeSession
    from fauja.ui_generated.views import MAIN_WINDOW, VIEW_FACTORIES

    from IDE.i18n import default_messages
    (tmp_path / "ide-language.json").write_text(json.dumps({"language": "JA", "interface": "ES"}), "utf-8")
    window = VIEW_FACTORIES[MAIN_WINDOW]()
    qtbot.addWidget(window)
    session = IdeSession(window, environment_path=tmp_path / "ide-environment.json")
    assert session.texts.interface == "JA"
    assert window.nodes["execute"].text() == default_messages("ide", "JA")["Exécuter"]
    assert session.configuration_button.text() == default_messages("ide", "JA")["Configuration"]
    assert session.editor.toPlainText().startswith("大文字:")
    sidebar = session.panes.sidebar_catalog
    sidebar.show_clicked_keyword(0)
    assert session.texts.help("Exemples de syntaxe") in sidebar.details.toPlainText()
    initial = "MAJUSCULX:\n    .X: \"Ada\""
    session.editor.setPlainText(initial)
    analyze_from_editor(None, window)
    diagnostic = window.nodes["diagnostics"].text()
    assert "MAJUSCULX" in diagnostic and "行" in diagnostic and "inconnu" not in diagnostic

    folder = session.texts.prepare_folder()
    pack = folder / "ide" / "fi.json"
    pack.write_text(json.dumps({"name": "Suomi", "messages": {"Exécuter": "Suorita"}}), "utf-8")
    dialog = session.open_language_dialog()
    dialog.findChild(QAbstractButton, "translations_reload").click()
    choice = dialog.findChild(QComboBox, "interface_language")
    assert choice.findData("FI") > 0
    choice.setCurrentIndex(choice.findData("FI"))
    dialog.reject()
    assert session.texts.interface == "JA" and "FI" not in session.texts.interfaces
    assert window.nodes["execute"].text() == default_messages("ide", "JA")["Exécuter"]
    dialog = session.open_language_dialog()
    dialog.findChild(QAbstractButton, "translations_reload").click()
    choice = dialog.findChild(QComboBox, "interface_language")
    choice.setCurrentIndex(choice.findData("FI"))
    dialog.findChild(QAbstractButton, "language_apply").click()
    assert language_settings(session.language_path) == ("JA", "FI")
    assert window.nodes["execute"].text() == "Suorita"
    assert session.configuration_button.text() == default_messages("ide", "JA")["Configuration"]
    assert session.editor.toPlainText() == initial
    dialog = session.open_language_dialog()
    content = dialog.findChild(QComboBox, "script_language")
    assert content.count() == 6
    assert "一部未翻訳" in content.itemText(content.findData("JA"))
    assert content.itemText(content.findData("SV")) == "Svenska"
    content.setCurrentIndex(content.findData("SV"))
    dialog.findChild(QAbstractButton, "language_apply").click()
    assert session.texts.interface == "SV"
    assert window.nodes["execute"].text() == default_messages("ide", "SV")["Exécuter"]
    assert language_settings(session.language_path) == ("SV", "")
    assert session.editor.toPlainText() == initial
    session.active.saved_source = initial
