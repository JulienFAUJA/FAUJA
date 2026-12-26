# SPDX-License-Identifier: MPL-2.0
"""Per-user Windows setup. No elevation, account or running broker required."""
from pathlib import Path
import os
import shutil
import subprocess
import sys
import tempfile

from PySide6.QtCore import QUrl
from PySide6.QtGui import QDesktopServices, QPixmap
from PySide6.QtMultimedia import QMediaPlayer, QVideoSink
from PySide6.QtWidgets import QApplication, QVBoxLayout
from fhud.ui import install_application_theme

from FaujaLang.extension_packages import Packages, check
from FaujaLang.extensions import _save
from FaujaLang.languages import LANGUAGES, check_language, language_label
from FaujaLang.vision import profile
from IDE.i18n import default_messages
from . import __version__
from .community_ide import ROOT, TaskWindow, button, row, set_label, widget


def install_app(root, home, names, ide, lang, stop, progress):
    """Prepare a fresh app alongside the previous one. User profiles live elsewhere."""
    lang = check_language(lang)
    home.mkdir(exist_ok=True, parents=True)
    app = home / "app"
    if app.exists() and (app.is_symlink() or app.is_junction() or not (app / ".fauja-install").is_file()):
        raise FileExistsError(str(app))
    packs = Packages.from_install(home)
    if not (root / "FAUJA.exe").is_file():
        raise FileNotFoundError("FAUJA.exe")
    with tempfile.TemporaryDirectory(dir=home, prefix="setup-") as tmp:
        temp = Path(tmp)
        stage = temp / "app"
        def copy(source, dest):
            check(stop)
            return shutil.copy2(source, dest)
        progress("FAUJA", 0)
        shutil.copytree(root, stage, copy_function=copy, ignore=shutil.ignore_patterns("__pycache__"))
        (stage / ".fauja-install").write_text(__version__, encoding="ascii")
        if not ide:
            (stage / "console-only").touch()
        check(stop)
        packs.install(names, stop, progress)
        previous = temp / "previous"
        if app.exists():
            app.rename(previous)
        try:
            stage.rename(app)
        except OSError:
            if previous.exists():
                previous.rename(app)
            raise
    _save(home / "preferences.json", {"language": lang})
    _save(home / "ide-language.json", {"language": lang})
    return app / "FAUJA.exe"


class Installer(TaskWindow):
    def __init__(self, home=None):
        super().__init__(home or profile())
        self.setWindowTitle("FAUJA Community Edition   ·   " + __version__)
        self.packs = Packages.from_install(self.home)
        self.resize(900, 590)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(32, 30, 32, 30)
        layout.setSpacing(14)
        top = row(layout)
        title = widget(top, "label", "FAUJA   /   Community Edition")
        font = title.font()
        font.setPointSize(18)
        title.setFont(font)
        title.setWordWrap(False)
        title.setMinimumWidth(310)
        top.addStretch()
        self.locale = widget(top, "combo", items=[])
        for code, name in LANGUAGES.items():
            self.locale.addItem(name, code)
        self.locale.setCurrentIndex(self.locale.findData(self.lang))
        self.locale.currentIndexChanged.connect(lambda: self.update_text(self.locale.currentData()))
        self.intro = widget(layout, "label")
        self.options = {}
        for key in ("IDE", "MEDIAPIPE_POSE"):
            self.options[key] = widget(layout, "neon_switch", checked=key == "IDE" or self.packs.current(key))
            self.options[key].toggled.connect(self.totals)
        self.note = widget(layout, "label")
        self.note.setWordWrap(True)
        terms = row(layout)
        self.accept_terms = widget(terms, "neon_switch", stretch=1, checked=False)
        self.licenses = button(terms, self.message("licenses"), self.read_terms)
        layout.addStretch()
        self.demo = widget(layout, "image", "Modux 3D")
        self.demo.setFixedHeight(245)
        self.demo.hide()
        self.player = QMediaPlayer(self)
        self.sink = QVideoSink(self)
        self.sink.videoFrameChanged.connect(self.video_frame)
        self.player.setVideoSink(self.sink)
        self.player.mediaStatusChanged.connect(self.demo_status)
        self.summary = widget(layout, "label")
        self.status = widget(layout, "label")
        self.status.setWordWrap(True)
        actions = row(layout)
        self.preview = button(actions, self.message("watch_demo"), self.toggle_preview)
        actions.addStretch()
        self.cancel = button(actions, self.message("cancel"), lambda: self.stop.set())
        self.cancel.setEnabled(False)
        self.start = button(actions, self.message("install"), self.install, primary=True)
        self.controls = [self.locale, *self.options.values(), self.accept_terms,
                         self.licenses, self.preview, self.start]
        self.accept_terms.toggled.connect(self.sync_start)
        self.launch = None
        self.update_text(self.lang)

    def update_text(self, lang):
        self.lang = lang
        t = self.message
        if not self.demo.isHidden():
            self.show_options()
        self.locale.setAccessibleName(default_messages("setup", lang)["language.content"])
        self.preview.setVisible(self.demo_path().is_file())
        set_label(self.preview, t("watch_demo"))
        for index, code in enumerate(LANGUAGES):
            self.locale.setItemText(index, language_label(code, t("partial_translation")))
        self.intro.setText(t("included"))
        for key, label in {
            "IDE": t("ide"),
            "MEDIAPIPE_POSE": t("pose"),
        }.items():
            set_label(self.options[key], label)
            if key != "IDE":
                self.options[key].setEnabled(not self.packs.current(key))
        self.note.setText(t("analysis"))
        set_label(self.licenses, t("licenses"))
        set_label(self.accept_terms, t("accept_terms"))
        self.sync_start()
        set_label(self.cancel, t("cancel"))
        set_label(self.start, t("install"))
        self.totals()
        self.status.setText(str(self.home / "app"))

    def read_terms(self):
        notice = ROOT / "licenses/NOTICES.txt"
        if not notice.is_file():
            notice = ROOT / "community/RUNTIME-LICENSE.txt"
        if not QDesktopServices.openUrl(QUrl.fromLocalFile(str(notice))):
            self.status.setText(str(notice))

    def sync_start(self):
        self.start.setEnabled(self.job is None and self.demo.isHidden() and self.accept_terms.isChecked())

    def selection(self):
        return [name for name, item in self.options.items() if name != "IDE" and item.isChecked()]

    def totals(self):
        size, disk = self.packs.size(self.selection())
        self.summary.setText(self.message("size", size=size, disk=disk))

    def video_frame(self, frame):
        if frame.isValid() and not self.demo.isHidden():
            image = frame.toImage()
            if not image.isNull():
                self.demo.setPixmap(QPixmap.fromImage(image.scaledToHeight(240)))

    def demo_path(self):
        locale = "FR" if self.lang == "FR" else "EN"
        return ROOT / "guides" / f"Modux-3D-{locale}.mp4"

    def toggle_preview(self):
        if self.demo.isHidden():
            self.play_demo()
        else:
            self.show_options()

    def demo_status(self, status):
        if (status in (QMediaPlayer.MediaStatus.EndOfMedia, QMediaPlayer.MediaStatus.InvalidMedia)
                and self.job is None and self.launch is None and not self.demo.isHidden()):
            self.show_options()

    def show_options(self):
        self.demo.hide()
        self.player.stop()
        for control in self.options.values():
            control.show()
        self.sync_start()
        self.note.setText(self.message("analysis"))
        set_label(self.preview, self.message("watch_demo"))

    def play_demo(self):
        path = self.demo_path()
        if path.is_file():
            self.start.setEnabled(False)
            set_label(self.preview, self.message("back_options"))
            for control in self.options.values():
                control.hide()
            info = self.message("demo")
            if self.lang not in ("FR", "EN"):
                info += " " + self.message("in_english")
            self.note.setText(info)
            self.demo.show()
            self.player.setSource(QUrl.fromLocalFile(str(path)))
            self.player.play()

    def closeEvent(self, event):
        self.player.stop()
        super().closeEvent(event)

    def failed(self, error):
        self.update_text(self.lang)
        super().failed(error)

    def poll(self):
        super().poll()
        if self.job is None and not self.launch and not self.demo.isHidden():
            self.show_options()

    def install(self):
        if not self.accept_terms.isChecked():
            return
        if self.launch:
            subprocess.Popen([self.launch], cwd=self.launch.parent)
            self.close()
            return
        self.play_demo()
        names, ide, lang = self.selection(), self.options["IDE"].isChecked(), self.lang
        def progress(name, value):
            self.progress = f"{name}   ·   {value} %"
        self.begin(lambda stop: install_app(ROOT, self.home, names, ide, lang, stop, progress), self.finished)

    def finished(self, launch):
        self.launch = launch
        for control in self.controls:
            control.setEnabled(control is self.start)
        self.status.setText(str(launch))
        self.preview.hide()
        set_label(self.start, self.message("launch"))
        self.summary.setText(self.message("complete"))


def main():
    app = QApplication(sys.argv)
    install_application_theme(app, __file__)
    if sys.argv[1:] == ["--verify"]:
        from .community_console import run
        from FaujaLang.extensions import ExtensionStore
        from .community_ide import open_ide
        home = profile()
        # A verification run must only write to a disposable directory beside the staged payload.
        if home.resolve() != (ROOT.parent / "verify").resolve() or home.exists():
            return 3
        if "NUDENET" in Packages.from_install(home).manifest["packages"]:
            return 9
        target = install_app(ROOT, home, ["MEDIAPIPE_POSE"], True, "FR", None, lambda *_: None)
        if not target.is_file() or run('UPPER TEXT="test"', ExtensionStore(home), console=True)["results"] != ["TEST"]:
            return 4
        import mediapipe
        if not mediapipe.tasks.vision.PoseLandmarker or not (target.parent / "licenses/NOTICES.txt").is_file():
            return 5
        window = open_ide(home)
        app.processEvents()
        session = window.ide_session
        if not session.catalog.resolve_verb("CHERCHER"):
            return 6
        session.community.actions[1][0].trigger()
        if len(session.documents) != 2 or "Hopper.jpg" not in session.editor.toPlainText():
            return 7
        session.change_languages("EN")
        if session.community.actions[1][0].text() != "Try the sample portrait":
            return 8
        window.close()
        return 0
    window = Installer()
    window.show()
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
