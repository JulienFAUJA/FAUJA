# SPDX-License-Identifier: MPL-2.0
"""Live preview of text and image documents edited with FaujaLang.LiveFile."""

from __future__ import annotations

from .i18n import tr
from pathlib import Path

from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import (QComboBox, QDialog, QFileDialog, QFormLayout,
                               QHBoxLayout, QLabel, QLineEdit, QMessageBox,
                               QPlainTextEdit, QPushButton, QStackedWidget,
                               QVBoxLayout)

from FaujaLang.file_editing import LiveFile


class LiveFileDialog(QDialog):
    def __init__(self, parent=None, path: Path | None = None):
        super().__init__(parent)
        self.setWindowTitle(tr(self, "Modifier un fichier en direct"))
        self.resize(920, 720)
        self.document: LiveFile | None = None
        self._updating = False
        self._text_timer = QTimer(self)
        self._text_timer.setSingleShot(True)
        self._text_timer.setInterval(350)
        self._text_timer.timeout.connect(self._commit_text)

        layout = QVBoxLayout(self)
        path_row = QHBoxLayout()
        self.path_field = QLineEdit(self)
        self.path_field.setPlaceholderText(tr(self, "Fichier texte ou image"))
        browse = QPushButton(tr(self, "Ouvrir…"), self)
        browse.clicked.connect(self.browse)
        path_row.addWidget(self.path_field)
        path_row.addWidget(browse)
        layout.addLayout(path_row)
        self.stack = QStackedWidget(self)
        self.text_editor = QPlainTextEdit(self)
        self.text_editor.textChanged.connect(self._text_changed)
        self.stack.addWidget(self.text_editor)
        self.image_preview = QLabel(tr(self, "Ouvrez une image pour l'aperçu"), self)
        self.image_preview.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.image_preview.setMinimumHeight(380)
        self.stack.addWidget(self.image_preview)
        layout.addWidget(self.stack, 1)

        controls = QFormLayout()
        self.action = QComboBox(self)
        for key in ("GRAYSCALE", "BLUR", "EDGE", "ROTATE", "RESIZE"):
            self.action.addItem(tr(self, key), key)
        self.argument = QLineEdit(self)
        self.argument.setPlaceholderText(tr(self, "Rayon, degrés ou largeur x hauteur"))
        controls.addRow(tr(self, "Action image"), self.action)
        controls.addRow(tr(self, "Paramètre"), self.argument)
        layout.addLayout(controls)

        actions = QHBoxLayout()
        self.apply_button = QPushButton(tr(self, "Appliquer"), self)
        self.apply_button.clicked.connect(self.apply_image)
        self.undo_button = QPushButton(tr(self, "Annuler modification"), self)
        self.undo_button.clicked.connect(self.undo)
        self.redo_button = QPushButton(tr(self, "Rétablir"), self)
        self.redo_button.clicked.connect(self.redo)
        self.save_button = QPushButton(tr(self, "Enregistrer"), self)
        self.save_button.clicked.connect(self.save)
        self.save_as_button = QPushButton(tr(self, "Enregistrer sous…"), self)
        self.save_as_button.clicked.connect(self.save_as)
        for button in (self.apply_button, self.undo_button, self.redo_button,
                       self.save_button, self.save_as_button):
            actions.addWidget(button)
        layout.addLayout(actions)
        self.status = QLabel(tr(self, "Aucun fichier ouvert"), self)
        layout.addWidget(self.status)
        self._refresh()
        if path is not None:
            self.open_path(path)

    def browse(self):
        filename, _ = QFileDialog.getOpenFileName(
            self, tr(self, "Ouvrir un fichier"), str(Path.home()),
            tr(self, "Images et textes (*.png *.jpg *.jpeg *.webp *.txt *.md *.json *.csv);;Tous les fichiers (*)"))
        if filename:
            self.open_path(Path(filename))

    def open_path(self, path: Path):
        try:
            document = LiveFile.open(path)
        except (OSError, ValueError) as error:
            self.status.setText(str(error))
            return False
        self._text_timer.stop()
        self.document = document
        self.path_field.setText(str(path))
        self._refresh()
        return True

    def _text_changed(self):
        if not self._updating and self.document is not None and self.document.kind == "TEXT":
            self._text_timer.start()

    def _commit_text(self):
        if self.document is not None and self.document.kind == "TEXT":
            value = self.text_editor.toPlainText()
            if value != self.document.value:
                self.document.edit("SET", TEXT=value)
                self._refresh_buttons()

    def apply_image(self):
        if self.document is None or self.document.kind != "IMAGE":
            return
        action = self.action.currentData()
        raw = self.argument.text().strip()
        options = {}
        try:
            if action == "BLUR":
                options["RADIUS"] = float(raw or 2)
            elif action == "ROTATE":
                options["ANGLE"] = float(raw or 0)
            elif action == "RESIZE":
                width, height = raw.lower().replace(" ", "").split("x")
                options.update(WIDTH=int(width), HEIGHT=int(height))
            self.document.edit(action, **options)
        except (ValueError, OSError) as error:
            self.status.setText(str(error))
            return
        self._refresh()

    def undo(self):
        self._text_timer.stop()
        self._commit_text()
        if self.document is not None and self.document.undo():
            self._refresh()

    def redo(self):
        self._text_timer.stop()
        self._commit_text()
        if self.document is not None and self.document.redo():
            self._refresh()

    def save(self):
        if self.document is None or self.document.source is None:
            return self.save_as()
        self._text_timer.stop()
        self._commit_text()
        try:
            with self.document.prepare(self.document.source, overwrite=True) as prepared:
                prompt = QMessageBox(self)
                prompt.setWindowTitle(tr(self, "Confirmer l'enregistrement"))
                prompt.setText(tr(self, "Le fichier original sera remplacé par les modifications prévisualisées."))
                overwrite = prompt.addButton(tr(self, "Écraser l'original"), QMessageBox.ButtonRole.AcceptRole)
                copy = prompt.addButton(tr(self, "Enregistrer une copie…"), QMessageBox.ButtonRole.ActionRole)
                prompt.addButton(tr(self, "Annuler"), QMessageBox.ButtonRole.RejectRole)
                prompt.exec()
                if prompt.clickedButton() is copy:
                    return self.save_as()
                if prompt.clickedButton() is not overwrite:
                    self.status.setText(tr(self, "Enregistrement annulé ; original conservé"))
                    return False
                target = prepared.commit()
        except (OSError, ValueError) as error:
            self.status.setText(str(error))
            return False
        self.status.setText(tr(self, 'Enregistré : {}', target))
        return True

    def save_as(self):
        if self.document is None:
            return False
        filename, _ = QFileDialog.getSaveFileName(self, tr(self, "Enregistrer sous"), self.path_field.text())
        if not filename:
            return False
        target = Path(filename)
        if target == self.document.source:
            return self.save()
        if target.exists() and target != self.document.source:
            QMessageBox.warning(self, tr(self, "Destination occupée"), tr(self, "Ce fichier existe déjà."))
            return False
        self._text_timer.stop()
        self._commit_text()
        try:
            self.document.save(target)
        except (OSError, ValueError) as error:
            self.status.setText(str(error))
            return False
        self.path_field.setText(str(target))
        self.status.setText(tr(self, 'Enregistré : {}', target))
        return True

    def _refresh_buttons(self):
        present = self.document is not None
        self.undo_button.setEnabled(present and self.document.can_undo)
        self.redo_button.setEnabled(present and self.document.can_redo)
        self.save_button.setEnabled(present)
        self.save_as_button.setEnabled(present)
        self.apply_button.setEnabled(present and self.document.kind == "IMAGE")

    def _refresh(self):
        self._updating = True
        try:
            if self.document is None:
                self.stack.setCurrentIndex(0)
                self.text_editor.clear()
                return
            if self.document.kind == "TEXT":
                self.stack.setCurrentIndex(0)
                cursor = self.text_editor.textCursor()
                position = cursor.position()
                self.text_editor.setPlainText(self.document.value)
                cursor.setPosition(min(position, len(self.document.value)))
                self.text_editor.setTextCursor(cursor)
            else:
                self.stack.setCurrentIndex(1)
                pixmap = QPixmap()
                pixmap.loadFromData(self.document.preview_png(), "PNG")
                self.image_preview.setPixmap(pixmap.scaled(
                    820, 520, Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation))
            self.status.setText(tr(self, "Aperçu en mémoire — enregistrer pour écrire le fichier"))
        finally:
            self._updating = False
            self._refresh_buttons()
