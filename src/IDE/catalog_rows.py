# SPDX-License-Identifier: MPL-2.0
"""Lignes de catalogue FHUD avec actions compactes et accessibles."""

from PySide6.QtCore import QRectF, QSize, Qt
from PySide6.QtGui import QColor, QFontMetrics, QPainter, QPainterPath, QPen
from PySide6.QtWidgets import (QHBoxLayout, QLabel, QLayout, QSizePolicy,
                               QStyledItemDelegate, QStyle, QToolButton,
                               QVBoxLayout, QWidget)

from fhud.vector import cut_path, draw_symbol

from .keyword_badges import ImplementationBadge, MUTED_COLOR, StabilityBadge


_STACKED_ACTIONS_ROLE = Qt.ItemDataRole.UserRole + 12
_STACKED_ROW_HEIGHT = 63


class _RowBackground(QStyledItemDelegate):
    """Conserve le surlignage du catalogue, sans redessiner le texte sous la ligne."""

    def __init__(self, listing):
        super().__init__(listing)
        self.listing = listing

    def sizeHint(self, option, index):
        if index.data(_STACKED_ACTIONS_ROLE):
            return QSize(0, _STACKED_ROW_HEIGHT)
        return QSize(180, 62 if index.data(Qt.ItemDataRole.UserRole + 2) else 56)

    def paint(self, painter, option, index):
        theme = self.listing._theme
        rect = option.rect.adjusted(2, 2, -2, -2)
        selected = bool(option.state & QStyle.StateFlag.State_Selected)
        hovered = bool(option.state & QStyle.StateFlag.State_MouseOver)
        muted = index.data(Qt.ItemDataRole.UserRole + 11) is False
        painter.save()
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        if selected or hovered:
            outline = MUTED_COLOR if muted else theme.accent if selected else theme.border_color
            painter.setPen(QPen(QColor(outline), 1.5))
            painter.setBrush(QColor("#202a35" if muted else
                                    "#0b3444" if selected else "#0a2634"))
            painter.drawRoundedRect(rect, 3, 3)
        elif index.row() < self.listing.count() - 1:
            painter.setPen(QPen(QColor(MUTED_COLOR if muted else theme.border_color), 1))
            painter.drawLine(rect.left() + 15, rect.bottom(), rect.right() - 15, rect.bottom())
        painter.restore()


class _ActionButton(QToolButton):
    def __init__(self, label, symbol, parent=None, *, muted=False):
        super().__init__(parent)
        self.symbol = symbol
        self.muted = muted
        self.setFixedSize(34, 34)
        self.setToolTip(label)
        self.setAccessibleName(label)
        self.setCursor(Qt.CursorShape.PointingHandCursor)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        color = QColor(MUTED_COLOR if self.muted else
                       "#70f5ff" if self.underMouse() or self.hasFocus() else "#00e5ff")
        if self.symbol == "delete" and not self.muted:
            color = QColor("#f02ccb")
        rect = QRectF(self.rect()).adjusted(2, 2, -2, -2)
        painter.setPen(QPen(color, 1.1))
        painter.setBrush(QColor("#1a2633" if self.muted else
                                "#123047" if self.underMouse() else "#07182b"))
        painter.drawPath(cut_path(rect, 7))
        icon = rect.adjusted(7, 7, -7, -7)
        if self.symbol in {"play", "export", "folder"}:
            draw_symbol(painter, icon, self.symbol, color.name())
        else:
            self._paint_local_symbol(painter, icon, color)
        painter.end()

    def _paint_local_symbol(self, painter, rect, color):
        painter.save()
        painter.translate(rect.left(), rect.top())
        painter.scale(rect.width() / 24, rect.height() / 24)
        painter.setPen(QPen(color, 1.8, Qt.PenStyle.SolidLine,
                            Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))
        painter.setBrush(Qt.BrushStyle.NoBrush)
        if self.symbol == "save":
            path = QPainterPath()
            path.moveTo(3, 3)
            path.lineTo(18, 3)
            path.lineTo(21, 6)
            path.lineTo(21, 21)
            path.lineTo(3, 21)
            path.closeSubpath()
            painter.drawPath(path)
            painter.drawRect(QRectF(7, 3, 10, 7))
            painter.drawRect(QRectF(7, 14, 10, 7))
        elif self.symbol == "edit":
            path = QPainterPath()
            path.moveTo(5, 16)
            path.lineTo(15, 6)
            path.lineTo(19, 10)
            path.lineTo(9, 20)
            path.lineTo(4, 21)
            path.closeSubpath()
            painter.drawPath(path)
            painter.drawLine(4, 21, 21, 21)
        elif self.symbol == "view":
            path = QPainterPath()
            path.moveTo(2, 12)
            path.cubicTo(7, 4, 17, 4, 22, 12)
            path.cubicTo(17, 20, 7, 20, 2, 12)
            painter.drawPath(path)
            painter.drawEllipse(QRectF(9, 9, 6, 6))
        elif self.symbol == "delete":
            painter.drawLine(5, 6, 19, 6)
            painter.drawLine(9, 4, 15, 4)
            painter.drawRect(QRectF(7, 8, 10, 12))
            painter.drawLine(10, 11, 10, 17)
            painter.drawLine(14, 11, 14, 17)
        painter.restore()


class CatalogActionRow(QWidget):
    def __init__(self, listing, item, title, actions, *, subtitle=None,
                 stability=None, executable=None, stacked=False):
        super().__init__(listing)
        self.listing = listing
        self.item = item
        self.buttons = {}
        self.muted = executable is False
        self._stacked_title = title if stacked else None
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        layout = QVBoxLayout(self) if stacked else QHBoxLayout(self)
        margins = (6, 2, 6, 2) if stacked else (17, 2, 8, 2)
        layout.setContentsMargins(*margins)
        layout.setSpacing(1 if stacked else 5)
        labels = QVBoxLayout()
        labels.setContentsMargins(0, 0, 0, 0)
        labels.setSpacing(0)
        title_row = QHBoxLayout()
        title_row.setContentsMargins(0, 0, 0, 0)
        title_row.setSpacing(0)
        title_row.setSizeConstraint(QLayout.SizeConstraint.SetMinimumSize)
        self.title = QLabel(title, self)
        font = self.title.font()
        font.setPointSize(11)
        font.setBold(True)
        self.title.setFont(font)
        self.title.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        self.title.setContentsMargins(0, 0, 0, 0)
        title_color = MUTED_COLOR if self.muted else "#e1f5ff"
        self.title.setStyleSheet(f"color:{title_color}; background:transparent; padding:0px; border:0px;")
        self.title.ensurePolished()
        text_width = QFontMetrics(self.title.font()).horizontalAdvance(title)
        if stacked:
            self.title.setSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Fixed)
            self.title.setAccessibleName(title)
        else:
            self.title.setFixedWidth(text_width + 20)
        self.title.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)
        title_row.addWidget(self.title, int(stacked))
        if stability is not None:
            title_row.addSpacing(12)
            title_row.addWidget(StabilityBadge(stability, self, muted=self.muted))
        if executable is False:
            title_row.addSpacing(8)
            title_row.addWidget(ImplementationBadge(self))
        if not stacked:
            title_row.addStretch(1)
        labels.addLayout(title_row)
        if subtitle:
            self.subtitle = QLabel(subtitle, self)
            subtitle_color = MUTED_COLOR if self.muted else "#8fb9cb"
            self.subtitle.setStyleSheet(f"color:{subtitle_color}; background:transparent; font-size:12px;")
            self.subtitle.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)
            labels.addWidget(self.subtitle)
        layout.addLayout(labels, 1)
        action_row = QHBoxLayout() if stacked else layout
        if stacked:
            action_row.setSpacing(4)
            layout.addLayout(action_row)
        for key, label, symbol, callback in actions:
            button = _ActionButton(label, symbol, self, muted=self.muted)
            if stacked:
                button.setFixedSize(31, 31)
            button.setObjectName(key)
            button.setEnabled(not self.muted)
            button.clicked.connect(lambda checked=False, callback=callback: callback())
            action_row.addWidget(button)
            self.buttons[key] = button
        if stacked:
            action_row.addStretch(1)

    def resizeEvent(self, event):
        super().resizeEvent(event)
        if self._stacked_title is not None:
            self.title.setText(self.title.fontMetrics().elidedText(
                self._stacked_title, Qt.TextElideMode.ElideRight, max(0, self.width() - 12)))

    def mousePressEvent(self, event):
        if self.muted:
            event.ignore()
            return
        self.listing.setCurrentItem(self.item)
        super().mousePressEvent(event)

    def mouseDoubleClickEvent(self, event):
        if self.muted:
            event.ignore()
            return
        self.listing.setCurrentItem(self.item)
        self.listing.itemDoubleClicked.emit(self.item)
        super().mouseDoubleClickEvent(event)


def attach_action_row(listing, item, title, actions, *, subtitle=None,
                      stability=None, executable=None, stacked=False):
    if not isinstance(listing.itemDelegate(), _RowBackground):
        listing.setItemDelegate(_RowBackground(listing))
    item.setData(Qt.ItemDataRole.UserRole + 2, bool(subtitle))
    item.setData(_STACKED_ACTIONS_ROLE, stacked)
    item.setSizeHint(QSize(0, _STACKED_ROW_HEIGHT if stacked else 62 if subtitle else 56))
    row = CatalogActionRow(listing, item, title, actions, subtitle=subtitle,
                           stability=stability, executable=executable, stacked=stacked)
    listing.setItemWidget(item, row)
    return row
