# SPDX-License-Identifier: MPL-2.0
"""Recognition dossier: paired photos and a read-only CyberFlux identity report."""
from .i18n import tr
from pathlib import Path

from PySide6.QtCore import QPointF, QSize, Qt
from PySide6.QtGui import QColor, QImageReader, QPainter, QPen, QPixmap
from PySide6.QtWidgets import QFrame, QFormLayout, QHBoxLayout, QLabel, QScrollArea, QSizePolicy, QVBoxLayout, QWidget
from fhud.ui import create_widget

from FaujaLang.result_presentation import ResultContent
from .image_view import ZoomImageView


class _PortraitWell(QFrame):
    def __init__(self, caption: str, parent=None):
        super().__init__(parent)
        self.setObjectName("portraitWell")
        layout = QVBoxLayout(self)
        layout.setContentsMargins(8, 9, 8, 9)
        self.heading = QLabel(caption)
        self.heading.setWordWrap(True)
        self.heading.setStyleSheet("color:#8cc6d5; font-size:10px; font-weight:700; letter-spacing:1px;")
        layout.addWidget(self.heading)
        self.image = QLabel()
        self.image.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.image.setTextFormat(Qt.TextFormat.PlainText)
        self.view = ZoomImageView(self.image)
        self.view.setFixedSize(512, 512)
        self.view.setAccessibleName(caption)
        self.view.setStyleSheet("QScrollArea, QScrollArea > QWidget > QWidget {background:#061422; border:0;}")
        layout.addWidget(self.view, 1, Qt.AlignmentFlag.AlignCenter)
        self.state = QLabel()
        self.state.setWordWrap(True)
        self.state.setStyleSheet("color:#7896a8; font-size:10px;")
        layout.addWidget(self.state)

    def set_photo(self, path: Path | None) -> None:
        reader = QImageReader(str(path)) if path is not None else None
        if reader is not None:
            reader.setAutoTransform(True)
            size = reader.size()
            if size.isValid() and (size.width() > 1600 or size.height() > 1600):
                reader.setScaledSize(size.scaled(QSize(1600, 1600), Qt.AspectRatioMode.KeepAspectRatio))
        pixmap = QPixmap.fromImage(reader.read()) if reader is not None else QPixmap()
        self.view.set_source(pixmap)
        if pixmap.isNull():
            self.image.setText(tr(self, "IMAGE INDISPONIBLE"))
            self.state.setText(tr(self, "Source absente") if path is None else tr(self, "Fichier inaccessible ou illisible"))
        else:
            self.state.setText(f"{pixmap.width()} × {pixmap.height()} px")
        self.setToolTip(str(path) if path is not None else tr(self, "Aucune ressource image fournie"))

    def paintEvent(self, event):
        super().paintEvent(event)
        painter = QPainter(self)
        painter.fillRect(self.rect(), QColor("#071b2a"))
        painter.setPen(QPen(QColor("#154153"), 1))
        painter.drawRect(self.rect().adjusted(0, 0, -1, -1))
        painter.setPen(QPen(QColor("#3cdae2"), 2))
        width, height, corner = self.width() - 2, self.height() - 2, 12
        for x, y, dx, dy in ((1, 1, 1, 1), (width, 1, -1, 1),
                              (1, height, 1, -1), (width, height, -1, -1)):
            painter.drawLine(x, y, x + corner * dx, y)
            painter.drawLine(x, y, x, y + corner * dy)


class RecognitionHud(QFrame):
    """An identity dossier, with no fabricated probabilities or biometric markers."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("recognitionHud")
        self.setMinimumWidth(1)
        self._beside_editor = None
        self.setStyleSheet("QLabel {color:#d5e9ef; background:transparent;}"
                           "QWidget {background:transparent;}")
        layout = QVBoxLayout(self)
        layout.setContentsMargins(14, 14, 14, 14)
        layout.setSpacing(12)
        title = QLabel(tr(self, "RECO / RAPPORT FACIAL"))
        title.setWordWrap(True)
        title.setStyleSheet("font-size:11px; color:#76acbd; font-weight:700; letter-spacing:1px;")
        layout.addWidget(title)
        self.state = QLabel()
        self.state.setWordWrap(True)
        self.state.setStyleSheet("color:#51ead2; font-size:10px; font-weight:700;")

        self.photo_scroll = QScrollArea(self)
        self.photo_scroll.setFrameShape(QFrame.Shape.NoFrame)
        self.photo_scroll.setWidgetResizable(True)
        self.photo_scroll.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.photo_scroll.setAccessibleName(tr(self, "Comparaison des deux portraits"))
        photo_strip = QWidget()
        photos = QHBoxLayout(photo_strip)
        photos.setContentsMargins(0, 0, 0, 0)
        photos.setSpacing(10)
        self.source_panel = _PortraitWell(tr(self, "01 / PHOTO ORIGINALE"))
        self.reference_panel = _PortraitWell(tr(self, "02 / RÉFÉRENCE RECO"))
        self.source_view, self.source_image = self.source_panel.view, self.source_panel.image
        self.reference_view, self.reference_image = self.reference_panel.view, self.reference_panel.image
        photos.addWidget(self.source_panel, 1)
        photos.addWidget(self.reference_panel, 1)
        photo_strip.setMinimumSize(photos.minimumSize())
        self.photo_scroll.setWidget(photo_strip)
        self.photo_scroll.setFixedHeight(photo_strip.minimumSizeHint().height()
                                         + self.photo_scroll.horizontalScrollBar().sizeHint().height())
        layout.addWidget(self.photo_scroll)
        layout.addWidget(self.state)

        self.form = create_widget("form", {"fields": [
            {"name": "name", "label": tr(self, "IDENTITÉ / NOM PRÉNOM"), "type": "text"},
            {"name": "score", "label": tr(self, "SCORE / DISTANCE L2²"), "type": "text"}]})
        self.form.setAccessibleName(tr(self, "Rapport de reconnaissance faciale"))
        self.form.setSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Maximum)
        self.form.layout().setContentsMargins(0, 0, 0, 0)
        fields = self.form.layout().itemAt(0).layout()
        fields.setRowWrapPolicy(QFormLayout.RowWrapPolicy.WrapAllRows)
        fields.setVerticalSpacing(5)
        # Keep the public FHUD form and replace its editors with selectable,
        # wrapping values: names must remain readable in a narrow debugger.
        for name in ("name", "score"):
            editor = self.form.fields[name]
            value = QLabel()
            value.setWordWrap(True)
            value.setTextFormat(Qt.TextFormat.PlainText)
            value.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
            value.setAccessibleName(editor.accessibleName())
            fields.replaceWidget(editor, value)
            editor.hide()
            editor.deleteLater()
            self.form.fields[name] = value
        for row in range(fields.rowCount()):
            heading = fields.itemAt(row, QFormLayout.ItemRole.LabelRole)
            if heading is not None:
                heading.widget().setStyleSheet("color:#729caf; font-size:10px; letter-spacing:1px;")
        self.form.submit_button.hide()
        self.form.error_label.hide()
        layout.addWidget(self.form)
        self.reference = QLabel()
        self.reference.setWordWrap(True)
        self.reference.setTextFormat(Qt.TextFormat.PlainText)
        self.reference.setStyleSheet("color:#7896a8; font-size:10px;")
        layout.addWidget(self.reference)
        layout.addStretch(1)
        self.set_beside_editor(False)

    def set_beside_editor(self, enabled: bool) -> None:
        """Keep the larger identity typography in the editor side panel."""
        if self._beside_editor == enabled:
            return
        self._beside_editor = enabled
        fields = self.form.layout().itemAt(0).layout()
        size = 42 if enabled else 30
        for name, color in (("name", "#e6f4f8"), ("score", "#55ebd4")):
            self.form.fields[name].setStyleSheet(
                f"font-size:{size}px; font-weight:700; color:{color}; padding:2px 0 5px 0;")
            self.form.fields[name].ensurePolished()
            self.form.fields[name].setMinimumHeight(self.form.fields[name].fontMetrics().height() + 7)
        for row in range(fields.rowCount()):
            heading = fields.itemAt(row, QFormLayout.ItemRole.LabelRole)
            if heading is not None:
                size = 12 if enabled else 10
                heading.widget().setStyleSheet(f"color:#729caf; font-size:{size}px; letter-spacing:1px;")
        fields.invalidate()
        self.form.layout().invalidate()
        self.form.layout().activate()
        self.form.updateGeometry()
        self.layout().invalidate()
        self.layout().activate()
        self.updateGeometry()

    def show_content(self, content: ResultContent) -> None:
        metadata = dict(content.metadata)
        self.form.fields["name"].setText(content.text)
        self.form.fields["score"].setText(metadata.get("Distance au carré", tr(self, "Indisponible")))
        self.state.setText(tr(self, "● CORRESPONDANCE") if metadata.get("État") == "Reconnu" else "● " + content.text.upper())
        self.reference.setText(tr(self, "DISTANCE L2² · Plus faible = plus proche\n") +
                               (tr(self, "RÉF. ") + metadata["Identifiant"] if metadata.get("Identifiant") else tr(self, "Aucune identité de référence")))
        self.source_panel.set_photo(content.source_path)
        self.reference_panel.set_photo(content.path)
        self.layout().invalidate()
        self.updateGeometry()

    def paintEvent(self, event):
        super().paintEvent(event)
        painter = QPainter(self)
        painter.fillRect(self.rect(), QColor("#06131f"))
        painter.setPen(QPen(QColor("#21505e"), 1))
        painter.drawRect(self.rect().adjusted(0, 0, -1, -1))
        painter.setPen(QPen(QColor("#3cdae2"), 2))
        painter.drawLine(QPointF(14, 0), QPointF(min(self.width() - 14, 130), 0))
        painter.drawLine(QPointF(self.width() - 60, self.height() - 1),
                         QPointF(self.width() - 14, self.height() - 1))
