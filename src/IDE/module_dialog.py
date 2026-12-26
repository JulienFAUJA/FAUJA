# SPDX-License-Identifier: MPL-2.0
"""FHUD views for authoring and reviewing user extensions. No Python code runs here."""

from __future__ import annotations

from PySide6.QtCore import QSignalBlocker, Qt, QUrl
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import QFormLayout, QHBoxLayout, QVBoxLayout, QWidget
from fhud.ui import apply_theme, confirm, create_widget
from fhud.ui.theme import load_project_theme

from FaujaLang.languages import LANGUAGES, REFERENCE_LANGUAGES
from FaujaLang.module_texts import MODULE, Text
from .module_labels import label
from .i18n import for_widget


def _dialog(parent, name, title, size):
    dialog = create_widget("dialog_separated", {
        "title": title, "message": "", "details": "", "buttons": [],
    }, parent)
    dialog.setObjectName(name)
    dialog.setWindowTitle("FAUJA · " + title)
    dialog.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose, False)
    dialog.resize(*size)
    host = QWidget(dialog)
    body = QVBoxLayout(host)
    body.setContentsMargins(8, 2, 8, 4)
    body.setSpacing(12)
    dialog.body.addWidget(host, 1)
    return dialog, body


def _label(text=""):
    item = create_widget("label", {"text": text})
    item.setTextFormat(Qt.TextFormat.PlainText)
    item.setWordWrap(True)
    return item


def _button(layout, text, slot, primary=False):
    button = create_widget("button_solid" if primary else "button_glow_cyan",
                           {"text": text, "accessible_name": text})
    button.clicked.connect(lambda: slot())
    button.setAutoDefault(False)
    layout.addWidget(button)
    return button


def _combo(layout, title, name):
    item = create_widget("combo", {"items": [], "accessible_name": title})
    item.setObjectName(name)
    item.setSizeAdjustPolicy(item.SizeAdjustPolicy.AdjustToMinimumContentsLengthWithIcon)
    item.setMinimumContentsLength(12)
    layout.addWidget(item, 1)
    return item


def _row(layout):
    line = QHBoxLayout()
    line.setSpacing(10)
    layout.addLayout(line)
    return line


def _form(layout):
    form = QFormLayout()
    form.setFieldGrowthPolicy(QFormLayout.FieldGrowthPolicy.AllNonFixedFieldsGrow)
    form.setHorizontalSpacing(14)
    form.setVerticalSpacing(10)
    layout.addLayout(form)
    return form


def _theme(dialog, parent):
    apply_theme(dialog, getattr(parent, "_fhud_theme", None) or load_project_theme(__file__))


class NewModule:
    def __init__(self, parent, store, language):
        self.store = store
        self.module = None
        self.language = language
        t = lambda key: label(for_widget(parent) or language, key)
        self.dialog, body = _dialog(parent, "new_module", t("draft"), (740, 558))
        body.addWidget(_label(t("explain")))
        form = _form(body)
        self.fields = {}
        for key, example in (("id", "LIBRARY"), ("verb", "BROWSE"), ("attrs", "TITLE, AUTHOR"),
                             ("variant", "BOOK")):
            item = create_widget("line_edit", {"accessible_name": t(key), "placeholder": example})
            item.setMinimumHeight(34)
            self.fields[key] = item
            item.setObjectName("module_" + key)
            title = _label(t(key))
            title.setWordWrap(False)
            title.setBuddy(item)
            form.addRow(title, item)
        self.status = _label(t("ids"))
        body.addWidget(self.status)
        body.addStretch()
        actions = _row(body)
        if store.has_example():
            self.example = _button(actions, t("example"), self.use_example)
            self.example.setObjectName("module_example")
        actions.addStretch()
        _button(actions, t("cancel"), self.dialog.reject)
        self.next = _button(actions, t("next"), self.create, True)
        for item in self.fields.values():
            item.textChanged.connect(self.validate)
            item.returnPressed.connect(self.create)
        self.validate()
        _theme(self.dialog, parent)
        self.fields["id"].setFocus()

    def use_example(self):
        try:
            self.module = self.store.example_draft()
        except (ValueError, OSError) as exc:
            self.status.setText(str(exc))
            return
        self.dialog.accept()

    def validate(self):
        self.next.setEnabled(all(self.fields[key].text().strip() for key in ("id", "verb")))

    def create(self):
        if not self.next.isEnabled():
            return
        values = {key: item.text().strip() for key, item in self.fields.items()}
        attrs = [name.strip() for name in values["attrs"].split(",") if name.strip()]
        try:
            self.module = self.store.draft(values["id"], values["verb"], attrs, variant=values["variant"])
        except (ValueError, OSError) as exc:
            self.status.setText(str(exc) + " · " + label(for_widget(self.dialog) or self.language, "ids"))
            return
        self.dialog.accept()


class ModuleEditor:
    """One item at a time. Never copy a fallback into an incomplete translation."""

    def __init__(self, parent, store, module, language):
        self.store, self.module = store, module
        self.ui = for_widget(parent) or language
        self.language = language
        self.items = dict(module.texts.items)
        self.targets = module.texts.targets
        self.current = None
        self.recent_gap = None
        self.loading = True
        t = self.text
        title = f"{t('title')}  ·  {module.id}"
        self.dialog, body = _dialog(parent, "module_translations", title, (928, 628))
        self.prompt = _label(t("prompt"))
        body.addWidget(self.prompt)
        selectors = _row(body)
        self.languages = _combo(selectors, t("language"), "module_languages")
        self.selector = _combo(selectors, t("target"), "module_targets")
        for code, name in LANGUAGES.items():
            self.languages.addItem(name, code)
        for target in self.targets:
            self.selector.addItem(self.target_title(target), target)
        gaps = list(module.texts.gaps())
        first = next((gap for gap in gaps if gap[1] == language),
                     gaps[0] if gaps else (MODULE, language, "name"))
        self.languages.setCurrentIndex(self.languages.findData(first[1]))
        self.selector.setCurrentIndex(self.targets.index(first[0]))

        content = _row(body)
        content.setSpacing(18)
        left = QFormLayout()
        left.setFieldGrowthPolicy(QFormLayout.FieldGrowthPolicy.AllNonFixedFieldsGrow)
        left.setVerticalSpacing(12)
        left.setHorizontalSpacing(12)
        content.addLayout(left, 5)
        self.inputs = []
        self.labels = []
        for field in MODULE.fields:
            multiline = field in ("help", "tutorial")
            widget = create_widget("text_edit" if multiline else "line_edit", {
                "accessible_name": t(field), "placeholder": t("placeholder_" + field),
            })
            widget.setObjectName("translation_" + field)
            if multiline:
                widget.setTabChangesFocus(True)
                widget.setMinimumHeight(82)
            title = _label(t(field))
            title.setBuddy(widget)
            self.labels.append(title)
            self.inputs.append(widget)
            title.setWordWrap(False)
            left.addRow(title, widget)
            widget.textChanged.connect(self.changed)
        right = QVBoxLayout()
        content.addLayout(right, 3)
        self.reference_title = _label()
        right.addWidget(self.reference_title)
        self.reference = create_widget("text_edit", {"accessible_name": t("reference")})
        self.reference.setReadOnly(True)
        self.reference.setObjectName("translation_reference")
        right.addWidget(self.reference, 1)
        self.progress = _label()
        right.addWidget(self.progress)
        self.status = _label()
        self.status.hide()
        body.addWidget(self.status)
        actions = _row(body)
        _button(actions, t("cancel"), self.dialog.reject)
        actions.addStretch()
        self.jump = _button(actions, t("jump"), self.next_missing)
        self.save_button = _button(actions, t("save_draft"), self.save, True)
        self.jump.setObjectName("translation_next")
        self.save_button.setObjectName("translation_save")
        self.languages.currentIndexChanged.connect(self.select)
        self.selector.currentIndexChanged.connect(self.select)
        self.select()
        _theme(self.dialog, parent)
        self.inputs[first[0].fields.index(first[2])].setFocus()

    def text(self, key):
        return label(self.ui, key)

    def target_title(self, target):
        if not target.path:
            return self.text("module")
        key = "variant" if target.path[0] == "variants" else "param" if len(target.path) > 2 else "verb"
        return f"{self.text(key)} · {target.label}"

    def select(self):
        self.loading = True
        target = self.targets[self.selector.currentIndex()]
        code = self.languages.currentData()
        self.current = target, code
        entry = self.items[self.current]
        key = target.fields[0]
        self.labels[0].setText(self.text(key))
        self.inputs[0].setAccessibleName(self.text(key))
        self.inputs[0].setPlaceholderText(self.text("placeholder_" + key))
        for index, value in enumerate(entry.values()):
            item = self.inputs[index]
            with QSignalBlocker(item):
                if index < 2:
                    item.setText(value)
                else:
                    item.setPlainText(value)
        self.show_reference()
        self.loading = False
        self.update_status()

    def show_reference(self):
        target, current = self.current
        choices = dict.fromkeys((*REFERENCE_LANGUAGES, self.language, *LANGUAGES))
        source = next((code for code in choices if code != current and
                       any(v.strip() for v in self.items[target, code].values())), None)
        if source:
            self.reference_title.setText(f"{self.text('reference')} · {LANGUAGES[source]}")
            values = self.items[target, source].values()
            self.reference.setPlainText("\n\n".join(f"{self.text(key)}\n{value}"
                                                    for key, value in zip(target.fields, values) if value.strip()))
        else:
            self.reference_title.setText(self.text("reference"))
            legacy = next((help_text for name, _, help_text in self.module.verbs
                           if target.path == ("verbs", name)), "")
            if target.path[:1] == ("variants",):
                legacy = next((text for _, name, text in self.module.variants if name == target.label), "")
            self.reference.setPlainText(legacy or self.text("empty"))

    def changed(self):
        if self.loading:
            return
        self.items[self.current] = Text(*(w.text().strip() if i < 2 else w.toPlainText()
                                          for i, w in enumerate(self.inputs)))
        self.update_status()

    def gaps(self):
        for code in LANGUAGES:
            for target in self.targets:
                for key in self.items[target, code].missing(target):
                    yield target, code, key

    def update_status(self):
        t = self.text
        target, code = self.current
        missing = list(self.gaps())
        incomplete = any(lang in REFERENCE_LANGUAGES for _, lang, _ in missing)
        self.prompt.setText(t("prompt" if incomplete else "optional" if missing else "complete"))
        self.jump.setEnabled(bool(missing))
        self.progress.setText(f"{t('missing')}\n" +
                              "   ·   ".join(f"{lang}  {sum(g[1] == lang for g in missing)}"
                                             for lang in dict.fromkeys((*REFERENCE_LANGUAGES, code))))
        with QSignalBlocker(self.languages):
            for i, (lang, name) in enumerate(LANGUAGES.items()):
                count = sum(g[1] == lang for g in missing)
                self.languages.setItemText(i, f"{name}   ·   {count}" if count else name + "   ✓")
        with QSignalBlocker(self.selector):
            for i, address in enumerate(self.targets):
                count = len(self.items[address, code].missing(address))
                suffix = f"   ·   {count}" if count else "   ✓"
                self.selector.setItemText(i, self.target_title(address) + suffix)
        entry = self.items[self.current]
        for index, key in enumerate(target.fields):
            self.labels[index].setText(self.text(key) + ("  *" if key in entry.missing(target) else ""))
        self.save_button.setText(t("save_draft") if incomplete else t("save"))
        self.save_button.setAccessibleName(self.save_button.text())
        self.status.setText(t("review"))
        self.status.setVisible(bool(self.module.digest) and self.items != self.module.texts.items)

    def next_missing(self):
        missing = list(self.gaps())
        if not missing:
            return
        target, code = self.current
        entries = [(address, lang, key) for lang in LANGUAGES
                   for address in self.targets for key in address.fields]
        origin = self.recent_gap if self.recent_gap and self.recent_gap[:2] == self.current else None
        offset = entries.index(origin) + 1 if origin else entries.index((target, code, target.fields[0]))
        lookup = set(missing)
        target, code, key = next(x for x in entries[offset:] + entries[:offset] if x in lookup)
        self.recent_gap = target, code, key
        self.focus(target, code, key)

    def focus(self, target, code, key):
        with QSignalBlocker(self.languages), QSignalBlocker(self.selector):
            self.languages.setCurrentIndex(self.languages.findData(code))
            self.selector.setCurrentIndex(self.targets.index(target))
        self.select()
        self.inputs[target.fields.index(key)].setFocus()

    def save(self):
        for (target, code), text in self.items.items():
            if target.path and text.label and (not text.label.isidentifier() or
                                               not text.label[0].isalpha() or len(text.label) > 63):
                self.focus(target, code, "keyword")
                self.status.setText(self.text("invalid"))
                self.status.show()
                return
        try:
            self.module = self.store.save_texts(self.module, self.items)
        except (OSError, ValueError) as exc:
            self.status.setText(str(exc))
            self.status.show()
            return
        self.dialog.accept()


class ModulePanel:
    """Same module controls in the full IDE and the Community package manager."""

    def __init__(self, dialog, body, store, language):
        self.parent, self.store, self.language = dialog, store, language
        t = self.text
        head = _row(body)
        self.selector = _combo(head, t("modules"), "local_modules")
        self.add = _button(head, t("new"), self.create, True)
        self.add.setObjectName("create_module")
        self.status = _label()
        body.addWidget(self.status)
        actions = _row(body)
        self.edit = _button(actions, t("translate"), self.translate)
        self.edit.setObjectName("edit_module_translations")
        self.toggle = _button(actions, t("enable"), self.toggle_selected)
        self.toggle.setObjectName("toggle_module")
        _button(actions, t("directory"), self.browse)
        self.selector.currentIndexChanged.connect(self.select)
        self.reload()

    def text(self, key):
        return label(for_widget(self.parent) or self.language, key)

    def reload(self, current=""):
        self.store.catalog(managed=False)
        self.active = self.store.active()
        self.modules = []
        root = self.store.root
        with QSignalBlocker(self.selector):
            self.selector.clear()
            for path in sorted(root.iterdir()) if root.is_dir() else ():
                if not path.is_dir() or path.name.startswith("."):
                    continue
                try:
                    module = self.store.describe(path.name)
                except (ValueError, OSError):
                    continue
                self.modules.append(module)
                name = module.title(self.language)
                self.selector.addItem(f"{name}  ·  {module.id}" if name != module.id else name, module.id)
            if current:
                self.selector.setCurrentIndex(max(0, self.selector.findData(current)))
        for item in (self.selector, self.edit, self.toggle):
            item.setVisible(bool(self.modules))
        self.select()

    def select(self):
        self.current = self.modules[self.selector.currentIndex()] if self.modules else None
        info = []
        if self.current:
            enabled = self.current.id in self.active
            key = "disable" if enabled else "enable"
            self.toggle.setText(self.text(key))
            self.toggle.setAccessibleName(self.text(key))
            texts = self.current.texts
            info.append(self.text("prompt" if not texts.reference_complete()
                                  else "optional" if any(texts.gaps()) else "complete"))
        if self.store.errors:
            info.append("\n".join(self.store.errors.values()))
        self.status.setText("   ".join(info))
        self.status.setVisible(bool(info))

    def browse(self):
        try:
            self.store.root.mkdir(exist_ok=True, parents=True)
            directory = self.current.folder if self.current else self.store.root
            QDesktopServices.openUrl(QUrl.fromLocalFile(str(directory)))
        except OSError as exc:
            self.error(exc)

    def error(self, exc):
        self.status.setText(str(exc))
        self.status.show()

    def create(self):
        form = NewModule(self.parent, self.store, self.language)
        if form.dialog.exec():
            self.translate(form.module)
        form.dialog.deleteLater()

    def translate(self, module=None):
        editor = ModuleEditor(self.parent, self.store, module or self.current, self.language)
        if editor.dialog.exec():
            self.reload(editor.module.id)
        editor.dialog.deleteLater()

    def toggle_selected(self):
        m = self.current
        try:
            if m.id in self.active:
                self.store.deactivate(m.id)
            else:
                if any(m.texts.gaps()) and confirm(self.parent, m.id, self.text("ask")):
                    self.translate()
                    return
                warning = "\n".join(filter(None, (str(m.folder), f"{m.id} {m.version}", ", ".join(m.permissions),
                                                  self.store.errors.get(m.id, ""), self.text("approve"))))
                if not confirm(self.parent, m.id, warning):
                    return
                self.store.activate(m.id, m.digest, qualified=True)
            self.reload(m.id)
        except (OSError, ValueError) as exc:
            self.error(exc)


def manage_modules(parent, store, language):
    dialog, body = _dialog(parent, "local_extensions", label(for_widget(parent) or language, "modules"), (710, 326))
    panel = ModulePanel(dialog, body, store, language)
    body.addStretch()
    _button(_row(body), panel.text("close"), dialog.accept)
    _theme(dialog, parent)
    dialog.exec()
    dialog.deleteLater()
