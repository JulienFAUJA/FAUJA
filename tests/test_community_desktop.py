# SPDX-License-Identifier: MPL-2.0
"""Black box contracts for the Community desktop, including cancellation."""
from hashlib import sha256
import json
from pathlib import Path
import threading
from zipfile import ZipFile

import pytest
from FaujaLang import ExecutionCancelled
from FaujaLang.extension_packages import Packages
from FaujaLang.extensions import ExtensionStore, MissingModules
from fauja.community_console import run, photo_script, save_png


def make_pack(root, name="NUDENET", file="nudenet/320n.onnx"):
    path = root / (name + ".zip")
    with ZipFile(path, "w") as archive:
        archive.writestr(file, b"example")
    return dict(file=path.name, bytes=path.stat().st_size, installed=7,
                sha256=sha256(path.read_bytes()).hexdigest())


def test_package_checks_and_cancellation(tmp_path):
    home = tmp_path / "home"
    data = {"packages": {"VISION": make_pack(tmp_path, "VISION", "numpy/a"),
                         "NUDENET": make_pack(tmp_path)}}
    pack = Packages(home, data, tmp_path)
    assert pack.required(["NUDENET"]) == ["VISION", "NUDENET"]
    stop = threading.Event()
    stop.set()
    with pytest.raises(ExecutionCancelled):
        pack.install(["NUDENET"], stop)
    assert not (home / "packages/NUDENET").exists()
    stop.clear()
    (tmp_path / "NUDENET.zip").write_bytes(b"corrupt")
    with pytest.raises(ValueError):
        pack.install(["NUDENET"], stop)
    assert not (home / "packages/VISION").exists()
    data["packages"]["NUDENET"] = make_pack(tmp_path, file="../outside")
    with pytest.raises(ValueError):
        pack.install(["NUDENET"], stop)
    assert not (home / "outside").exists()
    data["packages"]["NUDENET"] = make_pack(tmp_path)
    pack.install(["NUDENET"], stop)
    assert (home / "packages/NUDENET/nudenet/320n.onnx").read_bytes() == b"example"


def test_photo_script_and_safe_export(tmp_path):
    photo = tmp_path / "été 2026.jpg"
    photo.write_bytes(b"original")
    with pytest.raises(MissingModules):
        run(photo_script(photo), ExtensionStore(tmp_path))
    result = tmp_path / "result.png"
    result.write_bytes(b"result")
    with pytest.raises(FileExistsError):
        save_png(result, photo)
    assert photo.read_bytes() == b"original"
    dest = tmp_path / "personne.png"
    save_png(result, dest)
    assert dest.read_bytes() == result.read_bytes()


def test_console_shared_interpreter(tmp_path):
    store = ExtensionStore(tmp_path)
    assert run('MAJUSCULE:\n    .TEXTE: "bonjour"', store)["results"] == ["BONJOUR"]
    assert run('MAJUSCULE TEXTE="bonjour"', store, console=True)["results"] == ["BONJOUR"]
    with pytest.raises(MissingModules):
        run('EXTRAIRE PERSONNE SOURCE="photo.jpg"', store, console=True)


def test_consult_demo_before_install_preserves_options(qtbot, tmp_path, monkeypatch):
    from fauja import community_install as setup
    from IDE.i18n import default_messages

    # Only the player is replaced. No app, profile or packs should be created here.
    monkeypatch.setattr(setup, "ROOT", tmp_path)
    (tmp_path / "guides").mkdir()
    for lang in ("EN", "FR"):
        (tmp_path / "guides" / f"Modux-3D-{lang}.mp4").touch()
    played = []
    monkeypatch.setattr(setup.QMediaPlayer, "setSource", lambda _, url: played.append(url.fileName()))
    monkeypatch.setattr(setup.QMediaPlayer, "play", lambda _: None)
    home = tmp_path / "profile"
    dialog = setup.Installer(home)
    qtbot.addWidget(dialog)
    assert "NUDENET" not in dialog.options
    assert not dialog.start.isEnabled()
    dialog.accept_terms.setChecked(True)
    assert dialog.start.isEnabled()
    dialog.show()
    dialog.options["IDE"].setChecked(False)
    for code in ("FR", "ES", "JA", "NL", "SV", "EN"):
        dialog.locale.setCurrentIndex(dialog.locale.findData(code))
        labels = default_messages("setup", code)
        assert dialog.preview.isVisible()
        assert dialog.preview.text() == labels["community.watch_demo"]
        assert dialog.locale.accessibleName() == labels["language.content"]
        assert dialog.start.accessibleName() == dialog.start.text()
        dialog.preview.click()
        assert played[-1] == ("Modux-3D-FR.mp4" if code == "FR" else "Modux-3D-EN.mp4")
        assert dialog.demo.isVisible() and not dialog.start.isEnabled()
        assert dialog.preview.text() == labels["community.back_options"]
        if code not in ("FR", "EN"):
            assert labels["community.in_english"] in dialog.note.text()
        if code == "JA":
            dialog.demo_status(setup.QMediaPlayer.MediaStatus.EndOfMedia)
        else:
            dialog.preview.click()
        assert dialog.demo.isHidden() and dialog.start.isEnabled()
        assert not dialog.options["IDE"].isChecked()
        assert dialog.note.text() == labels["community.analysis"]
        assert dialog.job is None and not home.exists()


def test_open_community_console_and_palette_follow_language(qtbot, tmp_path):
    from types import SimpleNamespace
    from PySide6.QtWidgets import QWidget
    from IDE.i18n import Translations
    from fauja.community_ide import CommunityTools

    parent = QWidget()
    qtbot.addWidget(parent)
    tools = CommunityTools(tmp_path)
    qtbot.addWidget(tools)
    tools.texts = Translations(tmp_path, "ES")
    tools.session = SimpleNamespace(window=parent)
    tools.actions = []
    tools.lang = "ES"
    console = tools.open_console("console")
    assert console.windowTitle() == tools.texts("Console FAUJA")
    console.command.setText('UPPER TEXT="Ada"')
    tools.texts.select("JA")
    tools.set_language("JA")
    assert console.windowTitle() == tools.texts("Console FAUJA")
    assert console.status.text() == tools.texts.setup("community.command_tip")
    assert console.submit_button.accessibleName() == tools.texts.setup("community.run")
    assert console.command.text() == 'UPPER TEXT="Ada"'
    console.failed(ValueError("verbe inconnu : TEST"))
    assert tools.texts.help("verbe inconnu : {}", "TEST") in console.output.toPlainText()
    assert tools.open_console("palette") is console
    tools.texts.select("NL")
    tools.set_language("NL")
    assert console.status.text() == tools.texts.setup("community.interrupted")
    assert console.windowTitle() == console.output.accessibleName() == tools.texts("Palette de commandes")
    assert console.command.text() == 'UPPER TEXT="Ada"'
    console.close()
