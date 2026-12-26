# SPDX-License-Identifier: MPL-2.0
"""Retours de survol des contrôles interactifs de l'IDE."""

from PySide6.QtCore import QEvent, QObject, Qt, QTimer
from PySide6.QtGui import QColor
from PySide6.QtWidgets import QGraphicsDropShadowEffect
from shiboken6 import isValid


BUTTON_ACCENTS = {
    "cyan": "#00e7f2", "magenta": "#f02ccb", "green": "#30ef8d",
    "orange": "#ff9b38", "violet": "#9b69ff",
}


class IdeHover(QObject):
    """Ajoute un halo aux actions HUD et un curseur aux zones sélectionnables."""

    def __init__(self, window, tabs, files):
        super().__init__(window)
        self.tabs = tabs.tabBar()
        self.files = files
        self.file_viewport = files.viewport()
        self.buttons = set()
        for node in window.nodes.values():
            if node.property("presentation") != "outline":
                continue
            node.setCursor(Qt.CursorShape.PointingHandCursor)
            glow = QGraphicsDropShadowEffect(node)
            glow.setBlurRadius(22)
            glow.setOffset(0, 0)
            glow.setColor(QColor(BUTTON_ACCENTS.get(node.property("accent"), "#00e7f2")))
            glow.setEnabled(False)
            node.setGraphicsEffect(glow)
            node.installEventFilter(self)
            self.buttons.add(node)
        self.tabs.setMouseTracking(True)
        self.tabs.installEventFilter(self)
        self.files.installEventFilter(self)
        self._track_file_viewport()

    def _track_file_viewport(self):
        viewport = self.files.viewport()
        if viewport is not self.file_viewport:
            if isValid(self.file_viewport):
                self.file_viewport.removeEventFilter(self)
            self.file_viewport = viewport
        self.file_viewport.installEventFilter(self)

    def eventFilter(self, watched, event):
        kind = event.type()
        if watched is self.files and kind == QEvent.Type.Show:
            QTimer.singleShot(0, self._track_file_viewport)
        if watched in self.buttons and kind in (QEvent.Type.Enter, QEvent.Type.Leave,
                                                 QEvent.Type.EnabledChange):
            watched.graphicsEffect().setEnabled(kind == QEvent.Type.Enter and watched.isEnabled())
        elif watched is self.tabs and kind == QEvent.Type.MouseMove:
            self._set_cursor(watched, self.tabs.tabAt(event.position().toPoint()) >= 0)
        elif watched is self.file_viewport and kind == QEvent.Type.MouseMove:
            self._set_cursor(watched, self.files.indexAt(event.position().toPoint()).isValid())
        elif watched in (self.tabs, self.file_viewport) and kind == QEvent.Type.Leave:
            self._set_cursor(watched, False)
        return False

    @staticmethod
    def _set_cursor(widget, clickable):
        widget.setCursor(Qt.CursorShape.PointingHandCursor if clickable else Qt.CursorShape.ArrowCursor)
