# SPDX-License-Identifier: MPL-2.0
"""Dépôt explicite d'un seul chemin local dans un champ typé."""
from pathlib import Path
from PySide6.QtCore import QEvent, QObject


def local_path(mime, type_name):
    if not mime.hasUrls() or len(mime.urls()) != 1:
        return None
    url = mime.urls()[0]
    if not url.isLocalFile():
        return None
    path = Path(url.toLocalFile())
    if type_name == 'FILEPATH' and not path.is_file():
        return None
    if type_name == 'FOLDERPATH' and not path.is_dir():
        return None
    if type_name not in {'FILEPATH', 'FOLDERPATH', 'PATH'} or not path.exists():
        return None
    return str(path)


class PathDrop(QObject):
    def __init__(self, widget, type_name, commit):
        super().__init__(widget)
        self.type_name = type_name
        self.commit = commit
        widget.setAcceptDrops(True)
        widget.installEventFilter(self)
        widget.path_drop = self

    def eventFilter(self, watched, event):
        if event.type() in (QEvent.Type.DragEnter, QEvent.Type.DragMove, QEvent.Type.Drop):
            value = local_path(event.mimeData(), self.type_name)
            if value is None:
                event.ignore()
                return True
            event.acceptProposedAction()
            if event.type() == QEvent.Type.Drop:
                self.commit(value)
            return True
        return super().eventFilter(watched, event)
