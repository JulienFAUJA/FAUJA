# SPDX-License-Identifier: MPL-2.0
"""Stability and execution markers for keyword suggestion surfaces."""

from __future__ import annotations

from .i18n import tr
from PySide6.QtCore import QPoint, QRect, Qt
from PySide6.QtGui import QColor, QFont, QFontMetrics, QPainter, QPalette, QPen, QPolygon
from PySide6.QtWidgets import (QPushButton, QStyle, QStyleOptionViewItem,
                               QStyledItemDelegate)


STABILITY_ROLE = Qt.ItemDataRole.UserRole + 10
EXECUTABLE_ROLE = Qt.ItemDataRole.UserRole + 11

STABILITY_LABELS = {
    "stable": "stable",
    "experimental": "expérimental",
    "deprecated": "déprécié",
}
STABILITY_COLORS = {
    "stable": "#12f0b3",
    "experimental": "#ffb347",
    "deprecated": "#8a9bb4",
    "not_implemented": "#8994a5",
}
MUTED_COLOR = "#8994a5"
def badge_text(stability: str) -> str:
    return STABILITY_LABELS[stability]


class _StatusTag(QPushButton):
    """Non-interactive outlined status tag."""

    def __init__(self, text: str, color: str, parent=None):
        super().__init__(text, parent)
        self.setEnabled(False)
        self.setFlat(True)
        self.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.setCursor(Qt.CursorShape.ArrowCursor)
        self.setAutoDefault(False)
        self.setCheckable(False)
        font = self.font()
        font.setPixelSize(12)
        self.setFont(font)
        self.setStyleSheet(
            "QPushButton, QPushButton:disabled {"
            f"color:{color}; background:transparent; border:1px solid {color}; "
            "border-radius:5px; padding:1px 8px; font-size:12px; }"
        )
        self.ensurePolished()
        width = QFontMetrics(font).horizontalAdvance(text) + 24
        self.setFixedSize(width, 24)
        self.setAccessibleName(text)


class StabilityBadge(_StatusTag):
    """Non-clickable outlined status tag without the FHUD badge's dot."""

    def __init__(self, stability: str, parent=None, *, muted=False):
        text = tr(parent, badge_text(stability))
        color = MUTED_COLOR if muted else STABILITY_COLORS[stability]
        super().__init__(text, color, parent)
        self.setToolTip(tr(parent, 'Stabilité : {}', text))


class ImplementationBadge(_StatusTag):
    """Red non-clickable tag, separate from maturity and execution state."""

    def __init__(self, parent=None):
        super().__init__(tr(parent, "non-implémenté"), STABILITY_COLORS["not_implemented"], parent)
        self.setToolTip(tr(parent, "Cette commande est reconnue, mais son exécution n'est pas implémentée."))


class KeywordSuggestionDelegate(QStyledItemDelegate):
    """Paints stability badges and a separate executable marker in suggestion rows."""

    def paint(self, painter, option, index):
        stability = index.data(STABILITY_ROLE)
        executable = index.data(EXECUTABLE_ROLE)
        if stability is None and executable is None:
            super().paint(painter, option, index)
            return

        item_option = QStyleOptionViewItem(option)
        self.initStyleOption(item_option, index)
        label = item_option.text
        item_option.text = ""
        style = item_option.widget.style() if item_option.widget else None
        if style is not None:
            style.drawControl(QStyle.ControlElement.CE_ItemViewItem,
                              item_option, painter, item_option.widget)

        painter.save()
        painter.setFont(item_option.font)
        metrics = item_option.fontMetrics
        row = option.rect.adjusted(8, 0, -8, 0)
        badges = []
        if stability is not None:
            color = MUTED_COLOR if executable is False else STABILITY_COLORS[stability]
            badges.append((tr(item_option.widget, badge_text(stability)), color))
        if executable is False:
            badges.append((tr(item_option.widget, "non-implémenté"), STABILITY_COLORS["not_implemented"]))
        label_width = metrics.horizontalAdvance(label)
        badge_font = QFont(item_option.font)
        badge_font.setPixelSize(12)
        badge_metrics = QFontMetrics(badge_font)
        badge_widths = [badge_metrics.horizontalAdvance(text) + 24 for text, _ in badges]
        marker_width = 16 if executable is True else 0
        content_width = label_width + sum(badge_widths) + len(badges) * 8 + marker_width
        start = row.left()
        # Keep the keyword intact; when the row is narrow, badges yield space first.
        if content_width > row.width():
            badges = []
            badge_widths = []
            marker_width = 16 if executable is True else 0
        text_rect = QRect(start, row.top(), label_width + 2, row.height())
        text_color = (QColor(MUTED_COLOR) if executable is False else
                      item_option.palette.color(QPalette.ColorRole.HighlightedText)
                      if item_option.state & QStyle.StateFlag.State_Selected
                      else item_option.palette.color(QPalette.ColorRole.Text))
        painter.setPen(text_color)
        painter.drawText(text_rect, Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignLeft, label)
        x = start + label_width + 8
        for (text, color), width in zip(badges, badge_widths):
            if x > start + label_width + 8:
                x += 8
            self._draw_badge(painter, badge_font, badge_metrics, row,
                             x + width - 1, text, color)
            x += width
        if executable is True and x + marker_width <= row.right():
            marker = QRect(x, row.center().y() - 5, 9, 10)
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(QColor("#6be1aa"))
            painter.drawPolygon(QPolygon([
                QPoint(marker.left(), marker.top()),
                QPoint(marker.right(), marker.center().y()),
                QPoint(marker.left(), marker.bottom()),
            ]))
        painter.restore()

    @staticmethod
    def _draw_badge(painter, font, metrics, row, right, text, color):
        painter.setFont(font)
        width = metrics.horizontalAdvance(text) + 24
        height = min(24, row.height() - 4)
        rect = QRect(right - width + 1, row.center().y() - height // 2, width, height)
        accent = QColor(color)
        outline = QColor(accent)
        painter.setPen(QPen(outline, 1.25))
        painter.setBrush(Qt.BrushStyle.NoBrush)
        painter.drawRoundedRect(rect, 5, 5)
        painter.setPen(accent)
        painter.drawText(rect.adjusted(12, 0, -12, 0),
                         Qt.AlignmentFlag.AlignCenter, text)
