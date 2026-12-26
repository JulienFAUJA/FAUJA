# SPDX-License-Identifier: MPL-2.0
"""Onglets et contour de l'éditeur FAUJA."""

from .i18n import tr
from PySide6.QtCore import QEvent, QPoint, Qt
from PySide6.QtGui import QColor, QPainter, QPen
from PySide6.QtWidgets import QTabBar, QToolButton, QWidget


class TabCloseButton(QToolButton):
    """Croix de fermeture dessinée comme celle des onglets WebNav."""

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        if self.underMouse():
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(QColor(0, 229, 255, 48))
            painter.drawRoundedRect(self.rect().adjusted(1, 1, -1, -1), 4, 4)
        center = self.rect().center()
        for color, width in ((QColor(0, 229, 255, 65), 4),
                             (QColor("#D7FFFF" if self.underMouse() else "#35F2FF"), 1.7)):
            pen = QPen(color, width)
            pen.setCapStyle(Qt.PenCapStyle.RoundCap)
            painter.setPen(pen)
            painter.drawLine(center.x() - 4, center.y() - 4, center.x() + 4, center.y() + 4)
            painter.drawLine(center.x() + 4, center.y() - 4, center.x() - 4, center.y() + 4)
        painter.end()


class EditorOutline(QWidget):
    """Dessine le cadre de l'éditeur avec une ouverture sous l'onglet actif."""

    def __init__(self, editor, tabs):
        super().__init__(editor)
        self.editor = editor
        self.bar = tabs.tabBar()
        self.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setGeometry(editor.rect())
        editor.installEventFilter(self)
        self.bar.installEventFilter(self)
        tabs.currentChanged.connect(self.update)
        self.show()
        self.raise_()

    def eventFilter(self, watched, event):
        if watched is self.editor and event.type() == QEvent.Type.Resize:
            self.setGeometry(self.editor.rect())
            self.raise_()
        elif watched is self.bar and event.type() in (
            QEvent.Type.Resize, QEvent.Type.Move, QEvent.Type.LayoutRequest,
        ):
            self.update()
        return False

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setPen(QPen(QColor("#267196"), 1))
        right = self.width() - 1
        bottom = self.height() - 1
        painter.drawLine(0, 0, 0, bottom)
        painter.drawLine(0, bottom, right, bottom)
        painter.drawLine(right, bottom, right, 0)

        index = self.bar.currentIndex()
        if index >= 0:
            tab = self.bar.tabRect(index)
            tab_left = self.mapFromGlobal(self.bar.mapToGlobal(QPoint(tab.left(), 0))).x()
            tab_right = self.mapFromGlobal(self.bar.mapToGlobal(QPoint(tab.right(), 0))).x()
            if tab_left > 0:
                painter.drawLine(0, 0, min(right, tab_left), 0)
            if tab_right < right:
                painter.drawLine(max(0, tab_right), 0, right, 0)
        else:
            painter.drawLine(0, 0, right, 0)
        painter.end()


def add_close_button(tabs, index, page, close_tab):
    button = TabCloseButton(tabs.tabBar())
    button.setCursor(Qt.CursorShape.PointingHandCursor)
    button.setAccessibleName(tr(tabs, "Fermer l'onglet"))
    button.setToolTip(tr(tabs, "Fermer l'onglet"))
    button.setFixedSize(18, 18)
    button.setStyleSheet("background:transparent; border:0; padding:0;")
    button.clicked.connect(lambda: close_tab(tabs.indexOf(page)))
    tabs.tabBar().setTabButton(index, QTabBar.ButtonPosition.RightSide, button)
