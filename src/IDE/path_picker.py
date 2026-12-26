# SPDX-License-Identifier: MPL-2.0
"""Sélection de chemins depuis les valeurs vides de l'éditeur de scripts."""

from .i18n import tr
from pathlib import Path

from PySide6.QtCore import QEvent, QObject, Qt
from PySide6.QtGui import QTextCursor
from PySide6.QtWidgets import QComboBox, QDialog, QFileDialog, QLineEdit

from FaujaLang import complete
from .dialogs import create_file_picker, retire_file_picker
from .text_positions import python_position


class _FolderAddress(QObject):
    """Rend la barre de dossier Qt éditable sans perdre son menu de navigation."""

    def __init__(self, dialog):
        super().__init__(dialog)
        self.dialog = dialog
        self.combo = dialog.findChild(QComboBox, "lookInCombo")
        self.combo.setEditable(True)
        # Qt installs a completer when a combo becomes editable. Its popup can
        # consume Return before the location field receives it.
        self.combo.setCompleter(None)
        self.combo.setEditText(dialog.directory().absolutePath())
        self.edit = self.combo.lineEdit()
        self.pending_text = None
        self.edit.textEdited.connect(self._remember_text)
        self.edit.returnPressed.connect(self.navigate)
        self.edit.installEventFilter(self)
        dialog.directoryEntered.connect(self._show_directory)

    def _remember_text(self, value):
        self.pending_text = value
        self.dialog.setLabelText(QFileDialog.DialogLabel.LookIn, tr(self.dialog, "Entrée pour ouvrir"))

    def _show_directory(self, path):
        if self.pending_text is None:
            self.combo.setEditText(path)
            self.dialog.setLabelText(QFileDialog.DialogLabel.LookIn, tr(self.dialog, "Dossier"))

    def navigate(self):
        raw = (self.pending_text if self.pending_text is not None else self.edit.text()).strip()
        if len(raw) >= 2 and raw[0] == raw[-1] and raw[0] in {'"', "'"}:
            raw = raw[1:-1]
        path = Path(raw).expanduser()
        if not path.is_absolute():
            path = Path(self.dialog.directory().absolutePath()) / path
        selected_file = path if path.is_file() and self.dialog.fileMode() == QFileDialog.FileMode.ExistingFile else None
        directory = path.parent if selected_file else path
        if not directory.is_dir() or (path.is_file() and selected_file is None):
            self.combo.setToolTip(tr(self.dialog, "Chemin introuvable ou incompatible"))
            self.dialog.setLabelText(QFileDialog.DialogLabel.LookIn, tr(self.dialog, "Chemin introuvable"))
            return False
        self.pending_text = None
        self.dialog.setDirectory(str(directory))
        self.dialog.findChild(QLineEdit, "fileNameEdit").clear()
        if selected_file is not None:
            self.dialog.selectFile(str(selected_file))
        self.combo.setEditText(self.dialog.directory().absolutePath())
        self.combo.setToolTip("")
        self.dialog.setLabelText(QFileDialog.DialogLabel.LookIn, tr(self.dialog, "Dossier"))
        return True

    def choose_current(self):
        if self.pending_text is not None:
            if not self.navigate():
                self.edit.setFocus()
                return
            if (self.dialog.fileMode() == QFileDialog.FileMode.ExistingFile
                    and not self.dialog.findChild(QLineEdit, "fileNameEdit").text()):
                return
        self.dialog.accept()

    def eventFilter(self, watched, event):
        if (watched is getattr(self, "edit", None) and event.type() == QEvent.Type.KeyPress
                and event.key() in (Qt.Key.Key_Return, Qt.Key.Key_Enter)):
            self.navigate()
            return True
        return super().eventFilter(watched, event)


class ScriptPathPicker(QObject):
    def __init__(self, session):
        super().__init__(session.editor)
        self.session = session
        self.viewport = session.editor.viewport()
        self.viewport.installEventFilter(self)

    def eventFilter(self, watched, event):
        if (watched is self.viewport
                and event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton):
            cursor = self.session.editor.cursorForPosition(event.position().toPoint())
            kind = self._path_kind(cursor)
            if kind:
                self._choose(cursor, kind)
                return True
        return super().eventFilter(watched, event)

    def _path_kind(self, cursor):
        line = cursor.block().text()
        name, separator, value = line.lstrip(" \t").partition(":")
        if (not separator or not name.startswith(".") or value.strip()
                or cursor.positionInBlock() <= line.index(":")
                or cursor.hasSelection()):
            return None
        source = self.session.editor.toPlainText()
        result = complete(source, python_position(source, cursor.position()), self.session.catalog)
        context = result["context"]
        verb = self.session.catalog.resolve_verb(context.get("verb") or "")
        parent = context.get("parent", ())
        if verb is None or parent not in ((), ("FILE",)):
            return None
        attribute = self.session.catalog.resolve_attribute(verb, parent, name[1:])
        if attribute is None:
            return None
        if attribute.canonical == "DESTINATION" and not parent:
            return "directory"
        if attribute.canonical == "FILEPATH":
            return "file"
        return None

    def _choose(self, cursor, kind):
        session = self.session
        dialog = create_file_picker(
            session.window,
            tr(self.session.window, "Choisir un dossier") if kind == "directory" else tr(self.session.window, "Choisir un fichier"),
            session.path.parent if session.path else Path.cwd(),
            "directory" if kind == "directory" else "open",
            file_filter=tr(self.session.window, "Tous les fichiers (*)"),
        )
        address = _FolderAddress(dialog)
        dialog.choose_button.clicked.disconnect()
        dialog.choose_button.clicked.connect(address.choose_current)
        dialog.choose_button.setAutoDefault(False)
        try:
            if dialog.exec() != QDialog.DialogCode.Accepted or not dialog.selectedFiles():
                return
            path = dialog.selectedFiles()[0].replace("\\", "\\\\").replace('"', '\\"')
        finally:
            retire_file_picker(dialog)
        cursor.movePosition(QTextCursor.MoveOperation.EndOfBlock)
        cursor.insertText(' "' + path + '"' if not cursor.block().text().endswith(" ") else '"' + path + '"')
        session.editor.setTextCursor(cursor)
        session.editor.setFocus()
