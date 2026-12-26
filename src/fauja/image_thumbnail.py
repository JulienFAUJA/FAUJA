# SPDX-License-Identifier: MPL-2.0
"""Decode a bounded thumbnail with the same Qt codecs in both interfaces."""

from threading import current_thread, main_thread

from PySide6.QtCore import QSize, Qt
from PySide6.QtGui import QGuiApplication, QImage, QImageIOHandler, QImageReader


_offscreen_application = None


def ensure_thumbnail_application() -> None:
    """Called on the console's main thread before codecs can request fonts."""
    global _offscreen_application
    if current_thread() is main_thread() and QGuiApplication.instance() is None:
        from PySide6.QtWidgets import QApplication

        _offscreen_application = QApplication(["fauja", "-platform", "offscreen"])


def read_thumbnail(path, width: int, height: int):
    bounds = QSize(width, height)
    reader = QImageReader(str(path))
    if not isinstance(QGuiApplication.instance(), QGuiApplication) and bytes(reader.format()) in {b"svg", b"svgz"}:
        return QImage()
    reader.setAutoTransform(True)
    size = reader.size()
    if size.isValid():
        rotates = reader.transformation() & QImageIOHandler.Transformation.TransformationRotate90
        target = bounds.transposed() if rotates else bounds
        reader.setScaledSize(size.scaled(target, Qt.AspectRatioMode.KeepAspectRatio))
    image = reader.read()
    if image.isNull() or (image.width() <= width and image.height() <= height):
        return image
    return image.scaled(bounds, Qt.AspectRatioMode.KeepAspectRatio,
                        Qt.TransformationMode.SmoothTransformation)
