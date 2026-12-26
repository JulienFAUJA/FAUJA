# SPDX-License-Identifier: MPL-2.0
"""Local FAUJA editor. The catalogue, script operations and providers belong to FaujaLang."""
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import sys
import threading

from PySide6.QtCore import QLocale, Qt, QTimer, QUrl
from PySide6.QtGui import QDesktopServices, QShortcut
from PySide6.QtWidgets import QApplication, QDialog, QFileDialog, QHBoxLayout, QVBoxLayout, QWidget
from fhud.ui import choose_file, confirm, create_widget, install_application_theme

from FaujaLang import ExecutionCancelled, translate_script
from FaujaLang.extension_packages import Packages
from FaujaLang.extensions import ExtensionStore, MissingModules
from FaujaLang.languages import LANGUAGES, language_code
from FaujaLang.vision import profile
from .community_console import photo_script, run, save_png


ROOT = Path(__file__).resolve().parents[2]
PHOTOS = ROOT / "Photos" if (ROOT / "packages.json").exists() else ROOT / "docs/manuels/video/Photos"


def language(home):
    for filename in ("ide-language.json", "preferences.json"):
        try:
            lang = json.loads((home / filename).read_text("utf-8"))["language"]
            if lang in LANGUAGES:
                return lang
        except (OSError, ValueError, TypeError, KeyError):
            continue
    return language_code(QLocale.system().name())


def row(layout):
    line = QHBoxLayout()
    line.setSpacing(10)
    layout.addLayout(line)
    return line


def widget(layout, kind, text="", *, stretch=0, **props):
    if text:
        props["text"] = text
        props.setdefault("accessible_name", text)
    item = create_widget(kind, props)
    if kind == "combo" and (stretch or not props.get("items")):
        item.setSizeAdjustPolicy(item.SizeAdjustPolicy.AdjustToMinimumContentsLengthWithIcon)
        item.setMinimumContentsLength(12)
    layout.addWidget(item, stretch)
    return item


def button(layout, text, callback, *, primary=False):
    item = widget(layout, "button_solid" if primary else "button_glow_cyan", text)
    item.clicked.connect(lambda: callback())
    return item


def set_label(control, text):
    """Keep the text read by a screen reader in sync with the current language."""
    control.setText(text)
    control.setAccessibleName(text)


class TaskWindow(QWidget):
    """Keep long calls off the UI thread, including first-time vision model loading."""
    def __init__(self, home):
        super().__init__()
        self.home = home
        self.lang = language(home)
        self.pool = None
        self.job = None
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.poll)
        self.progress = ""
        self.stop = threading.Event()
        self.controls = []

    def message(self, key, **values):
        from .community_labels import message
        texts = getattr(self, "texts", None)
        if texts is not None:
            if key == "example":
                return texts.get("setup", self.lang, "community.example")
            if key == "guide" and self.lang not in ("FR", "EN"):
                key = "guide_en"
            return texts.setup("community." + key, **values)
        return message(self.lang, key, **values)

    def begin(self, fn, done):
        if self.job is not None:
            return
        self.stop = threading.Event()
        self.progress = self.message("working")
        self.done = done
        if self.pool is None:
            self.pool = ThreadPoolExecutor(1)
        self.job = self.pool.submit(fn, self.stop)
        for control in self.controls:
            control.setEnabled(False)
        self.cancel.setEnabled(True)
        self.timer.start(100)

    def poll(self):
        self.status.setText(self.progress)
        if not self.job.done():
            return
        self.timer.stop()
        job, self.job = self.job, None
        for control in self.controls:
            control.setEnabled(True)
        self.cancel.setEnabled(False)
        try:
            self.done(job.result())
        except ExecutionCancelled:
            self.set_status("cancelled")
        except Exception as error:
            self.failed(error)

    def set_status(self, key):
        self.status_key = key
        set_label(self.status, self.message(key))

    def failed(self, error):
        self.status.setText(str(error)[:160])

    def closeEvent(self, event):
        if self.job is not None:
            self.stop.set()
            event.ignore()
        else:
            if self.pool is not None:
                self.pool.shutdown(wait=False)
                self.pool = None
            super().closeEvent(event)


class CommunityTools(TaskWindow):
    """Add local providers and the example to the existing IDE's Scripts menu."""

    def __init__(self, home):
        super().__init__(home)
        self.store = ExtensionStore(home)
        self.packs = Packages.from_install(home)
        self.packs.enable()
        from weakref import WeakSet
        self.examples = WeakSet()
        self.comparison = None
        self.console = None
        layout = QVBoxLayout(self)
        self.status = widget(layout, "label", "FAUJA")
        self.cancel = button(layout, self.message("cancel"), lambda: self.stop.set())
        self.resize(490, 138)

    def attach(self, session):
        self.session = session
        self.texts = session.texts
        set_label(self.cancel, self.message("cancel"))
        self.setParent(session.window, Qt.WindowType.Dialog)
        self.lang = session.language
        t = self.message
        menu = session.actions_menu
        first = menu.actions()[0]
        self.actions = []
        for key, fn in [
            ("photo_menu", self.choose_photo),
            ("sample_menu", lambda: self.load_photo(PHOTOS / 'Hopper.jpg')),
            ("background_menu", self.background),
            ("extensions", self.manage),
            ("guide", self.guide),
        ]:
            action = menu.addAction(t(key), lambda checked=False, callback=fn: callback())
            self.actions.append((action, key))
            menu.insertAction(first, action)
        menu.insertSeparator(first)

        if self.store.errors:
            session.window.nodes["status"].setText(" · ".join(self.store.errors.values()))
            return
        session.window.nodes["status"].setText(t("start_tip"))

    def set_language(self, code):
        self.lang = code
        for action, key in self.actions:
            action.setText(self.message(key))
        set_label(self.cancel, self.message("cancel"))
        if self.console:
            self.console.set_language(code)

    def refresh(self):
        from FaujaLang.personal_builtins import load_catalog
        session = self.session
        base, error = load_catalog(session.builtin_profile)
        session.catalog = self.store.catalog(base=base)
        session.completion.catalog = session.catalog
        session.completion.refresh()
        sidebar = session.panes.sidebar_catalog
        sidebar.catalog = session.catalog
        sidebar.refresh_builtins()
        sidebar.refresh_search()
        sidebar.show_focused_keyword()
        if error or self.store.errors:
            session.window.nodes["status"].setText(error or " · ".join(self.store.errors.values()))

    def guide(self):
        folder = ROOT / "guides"
        if not folder.exists():
            folder = ROOT / "docs/manuels"
        path = folder / ("Demarrer-FR.pdf" if self.session.language == "FR" else "Start-EN.pdf")
        if not path.is_file() or not QDesktopServices.openUrl(QUrl.fromLocalFile(str(path))):
            self.session.window.nodes["status"].setText(str(path))

    def choose_photo(self):
        photo = choose_file(self.session.window, title=self.message("photo_open"),
                            file_filter="Images (*.png *.jpg *.jpeg *.bmp)")
        if photo:
            self.load_photo(photo)

    def load_photo(self, photo):
        script = translate_script(photo_script(photo), self.session.language, self.session.catalog)
        self.session._add_document(script)
        self.examples.add(self.session.active.document)
        self.session.editor.setFocus()
        self.session.window.nodes["status"].setText(self.message("photo_tip"))

    def background(self):
        session = self.session
        if session.active.document not in self.examples:
            session.window.nodes["status"].setText(self.message("photo_first"))
            return
        path = choose_file(session.window, title=self.message("background"),
                           file_filter="Images (*.png *.jpg *.jpeg)")
        if not path:
            return
        try:
            from FaujaLang import parse
            original = session.editor.toPlainText()
            items = parse(original)
            if len(items) != 1 or session.catalog.resolve_verb(items[0].verb).canonical != "EXTRAIRE":
                raise ValueError(self.message("own_tab"))
            lines = original.splitlines()
            from FaujaLang.translation import spelling
            verb = session.catalog.resolve_verb("EXTRAIRE")
            background = session.catalog.resolve_attribute(verb, (), "ARRIERE_PLAN")
            name = spelling(background, self.lang)
            line = f'    .{name}: "{path}"'
            previous = next((a for a in items[0].attributes if session.catalog.resolve_attribute(verb, (), a.name) is background), None)
            if previous:
                lines[previous.line - 1] = line
            else:
                lines.append(line)
            session.editor.selectAll()
            session.editor.insertPlainText("\n".join(lines))
        except (ValueError, AttributeError) as error:
            session.window.nodes["status"].setText(str(error))

    def present(self, record, result):
        from FaujaLang import parse
        if record.document not in self.examples or not result.get("results"):
            return
        output = result["results"][-1]
        if not isinstance(output, str) or not output.lower().endswith(".png"):
            return
        try:
            item, = parse(record.document.toPlainText())
            verb = self.session.catalog.resolve_verb(item.verb)
            source = next(a.value for a in item.attributes
                          if self.session.catalog.resolve_attribute(verb, (), a.name).canonical == "SOURCE")
            source = (record.path.parent if record.path else self.session.scripts_dir) / Path(source)
        except (TypeError, ValueError, StopIteration):
            return
        t = self.message
        dialog = QDialog(self.session.window)
        dialog.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose)
        dialog.setWindowTitle(t("photo_title"))
        dialog.resize(920, 640)
        body = QVBoxLayout(dialog)
        pictures = row(body)
        for label, path in ((t("original"), source), (t("result"), output)):
            column = QVBoxLayout()
            pictures.addLayout(column, 1)
            widget(column, "label", label)
            image = widget(column, "image", label, stretch=1)
            image.setMinimumSize(250, 230)
            image.set_image(path)
        message = widget(body, "label", t("unchanged"))
        def save():
            name, _ = QFileDialog.getSaveFileName(dialog, "PNG", "personne.png", "PNG (*.png)")
            if name:
                try:
                    save_png(output, name)
                    message.setText(name)
                except FileExistsError:
                    message.setText(t("rename"))
                except OSError as error:
                    message.setText(str(error))
        actions = row(body)
        button(actions, t("back"), dialog.close)
        button(actions, t("save_png"), save, primary=True)
        self.comparison = dialog
        dialog.show()

    def open_console(self, mode):
        if self.console is None:
            self.console = Console(self)
        self.console.set_mode(mode)
        self.console.show()
        self.console.raise_()
        self.console.command.setFocus()
        return self.console

    def manage(self, required=()):
        t = self.message
        if self.job is not None:
            self.show()
            return
        self.refresh()
        dialog = QDialog(self.session.window)
        dialog.setWindowTitle("FAUJA · " + t("extensions").rstrip("…"))
        dialog.setMinimumWidth(720)
        layout = QVBoxLayout(dialog)
        layout.setContentsMargins(22, 22, 22, 22)
        message = widget(layout, "label", t("choose_tools"))
        message.setWordWrap(True)
        absent = [name for name in required if name not in self.packs.manifest["packages"]
                  and not (self.store.root / name / "module.toml").is_file()]
        if absent:
            message.setText(t("outside")
                            + " · " + ", ".join(absent))
        selected = {}
        for key, label in (("MEDIAPIPE_POSE", t("pose_short")),
                           ("NUDENET", t("nude_short"))):
            if self.packs.current(key):
                widget(layout, "label", label + t("installed"))
            elif key in self.packs.manifest["packages"]:
                size, disk = self.packs.size([key])
                selected[key] = widget(layout, "neon_switch", f"{label}   ·   {size:.0f} MB / {disk:.0f} MB",
                                       checked=key in required)
            else:
                widget(layout, "label", label + t("unavailable"))
        widget(layout, "label", t("shared"))
        if "MEDIAPIPE_POSE" in selected:
            widget(layout, "label", t("analysis")).setWordWrap(True)
        from IDE.module_dialog import ModulePanel
        dialog.modules = ModulePanel(dialog, layout, self.store, self.lang)
        actions = row(layout)
        button(actions, t("close"), dialog.reject)
        install = button(actions, t("install"), dialog.accept, primary=True)
        def selected_packs_changed():
            install.setEnabled(any(option.isChecked() for option in selected.values()))
        for option in selected.values():
            option.toggled.connect(selected_packs_changed)
        selected_packs_changed()
        if dialog.exec():
            names = [name for name, option in selected.items() if option.isChecked()]
            if names:
                def progress(key, value):
                    self.progress = f"{key}   ·   {value} %"
                def installed(_):
                    self.refresh()
                    self.session.window.nodes["status"].setText(t("rerun"))
                    self.hide()
                self.setWindowTitle("FAUJA · " + t("extensions").rstrip("…"))
                self.show()
                self.begin(lambda stop: self.packs.install(names, stop, progress), installed)
        dialog.deleteLater()
        self.refresh()

class Console(TaskWindow):
    def __init__(self, tools):
        super().__init__(tools.home)
        self.tools = tools
        self.texts = tools.texts
        self.lang = tools.lang
        self.setParent(tools.session.window, Qt.WindowType.Dialog)
        self.resize(780, 400)
        layout = QVBoxLayout(self)
        self.output = widget(layout, "text_edit", read_only=True, stretch=1)
        self.status_key = "command_tip"
        self.status = widget(layout, "label", tools.message(self.status_key))
        self.command = widget(layout, "line_edit", placeholder=tools.message("example"), accessible_name="FAUJA")
        actions = row(layout)
        submit = button(actions, tools.message("run"), self.submit, primary=True)
        self.cancel = button(actions, tools.message("stop"), lambda: self.stop.set())
        self.cancel.setEnabled(False)
        self.command.returnPressed.connect(self.submit)
        self.controls = [self.command, submit]
        self.submit_button = submit
        self.set_mode("console")

    def set_mode(self, mode):
        self.mode = mode
        title = self.texts("Console FAUJA" if mode == "console" else "Palette de commandes")
        self.setWindowTitle(title)
        self.output.setAccessibleName(title)

    def set_language(self, code):
        self.lang = code
        self.set_mode(self.mode)
        if self.job is not None:
            self.progress = self.message("working")
            set_label(self.status, self.progress)
        else:
            self.set_status(self.status_key)
        self.command.setPlaceholderText(self.message("example"))
        set_label(self.submit_button, self.message("run"))
        set_label(self.cancel, self.message("stop"))

    def submit(self):
        text = self.command.text().strip()
        if not text or self.job is not None:
            return
        origin = self.tools.session.active.path or self.tools.session.scripts_dir / "console.fja"
        self.output.appendPlainText("> " + text)
        self.begin(lambda stop: run(text, self.tools.store, console=True, stop=stop, origin=origin), self.show_result)

    def show_result(self, value):
        self.output.appendPlainText("\n".join(map(str, value["results"])))
        self.command.selectAll()
        self.command.setFocus()
        self.set_status("done")

    def failed(self, error):
        self.output.appendPlainText(self.texts.diagnostic(error))
        self.set_status("interrupted")
        if isinstance(error, MissingModules):
            self.tools.manage(error.modules)


def open_ide(home=None):
    from fhud.runtime import ApplicationController
    from .ui_generated import VIEW_FACTORIES, MAIN_WINDOW, BINDINGS, HANDLERS
    from IDE.controller import IdeSession, execute_from_editor, analyze_from_editor
    from IDE.language import save_language
    home = (home or profile()).resolve()
    home.mkdir(exist_ok=True, parents=True)
    os.environ["FAUJA_IDE_PROFILE"] = str(home)
    if not (home / "ide-language.json").exists():
        save_language(home / "ide-language.json", language(home))
    controller = ApplicationController(VIEW_FACTORIES, MAIN_WINDOW, BINDINGS, handlers=HANDLERS)
    window = controller.open_window(MAIN_WINDOW)
    window.setMinimumSize(1280, 800)
    tools = CommunityTools(home)
    session = IdeSession(window, community=tools)
    controller.window_opened = session.locale.window_opened
    tools.attach(session)
    window.community_controller = controller
    for sequence, callback in (
        ("Ctrl+Return", lambda: execute_from_editor(controller, window)),
        ("F5", lambda: execute_from_editor(controller, window)),
        ("Ctrl+Shift+A", lambda: analyze_from_editor(controller, window)),
        ("Ctrl+N", session.new_file), ("Ctrl+O", session.open_dialog), ("Ctrl+S", session.save),
    ):
        QShortcut(sequence, window).activated.connect(callback)
    return window


def main():
    app = QApplication(sys.argv)
    install_application_theme(app, __file__)
    app.community_window = open_ide()
    app.community_window.show()
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
