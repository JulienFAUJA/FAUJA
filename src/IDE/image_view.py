# SPDX-License-Identifier: MPL-2.0
"""Zoomable image surface shared by file and recognition previews."""
from __future__ import annotations

from PySide6.QtCore import QEvent, QSize, Qt, Signal, QTimer
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import QFrame, QScrollArea


class ZoomImageView(QScrollArea):
    """Image fitted to the visible area, with Ctrl+wheel zoom and panning."""

    image_resized = Signal()

    def __init__(self, label: QLabel, parent=None):
        super().__init__(parent)
        self.image = label
        self._source = QPixmap()
        self._zoom = 1.0
        self._refreshing = False
        self._refresh_pending = False
        self._refresh_timer = QTimer(self)
        self._refresh_timer.setSingleShot(True)
        self._refresh_timer.timeout.connect(self.refresh)
        self.outer_scroll = None
        self.fit_height = 180
        self.setFrameShape(QFrame.Shape.NoFrame)
        self.setWidgetResizable(False)
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.setWidget(label)
        self.viewport().installEventFilter(self)
        label.installEventFilter(self)

    def set_source(self, source: QPixmap) -> None:
        self._source = source
        self._zoom = 1.0
        self.refresh()

    def refresh(self) -> None:
        if self._refreshing:
            self._refresh_pending = True
            return
        self._refreshing = True
        self._refresh_pending = False
        try:
            self._refresh_image()
        finally:
            self._refreshing = False
            if self._refresh_pending:
                self._refresh_timer.start(0)

    def _refresh_image(self) -> None:
        if self._source.isNull():
            self.image.clear()
            return
        area = self.viewport().size()
        if self.outer_scroll is not None:
            area = self.outer_scroll.viewport().size()
        if area.width() < 2 or area.height() < 2:
            return
        fitted = self._source.size().scaled(area, Qt.AspectRatioMode.KeepAspectRatio)
        target = QSize(max(1, round(fitted.width() * self._zoom)),
                       max(1, round(fitted.height() * self._zoom)))
        pixmap = self._source.scaled(target, Qt.AspectRatioMode.KeepAspectRatio,
                                     Qt.TransformationMode.SmoothTransformation)
        self.image.setPixmap(pixmap)
        self.image.resize(pixmap.size())
        if self.outer_scroll is not None:
            self.image_resized.emit()

    def eventFilter(self, watched, event):
        if (watched in (self.viewport(), self.image) and event.type() == QEvent.Type.Wheel
                and not event.modifiers() & Qt.KeyboardModifier.ControlModifier
                and self.outer_scroll is not None):
            inner = self.verticalScrollBar()
            delta = event.angleDelta().y()
            at_edge = (inner.maximum() == 0 or delta < 0 and inner.value() == inner.maximum()
                       or delta > 0 and inner.value() == inner.minimum())
            if at_edge:
                outer = self.outer_scroll.verticalScrollBar()
                outer.setValue(outer.value() - delta)
                event.accept()
                return True
        if watched in (self.viewport(), self.image) and event.type() == QEvent.Type.Wheel \
                and event.modifiers() & Qt.KeyboardModifier.ControlModifier:
            delta = event.angleDelta().y()
            if delta and not self._source.isNull():
                self._zoom = max(0.25, min(8.0, self._zoom * (1.25 if delta > 0 else 0.8)))
                self.refresh()
                event.accept()
                return True
        return super().eventFilter(watched, event)

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self.refresh()

    def showEvent(self, event):
        super().showEvent(event)
        self.refresh()
