# SPDX-License-Identifier: MPL-2.0
"""Vues Qt des résultats de scripts FAUJA."""

from __future__ import annotations

from .i18n import tr
import mimetypes
import threading
from pathlib import Path

from PySide6.QtCore import QEvent, QObject, QSize, Qt, QTimer, QUrl, Signal
from PySide6.QtGui import QColor, QIcon, QImageReader, QPalette, QPixmap
from PySide6.QtMultimedia import QAudioOutput, QMediaPlayer
from PySide6.QtMultimediaWidgets import QVideoWidget
from PySide6.QtWidgets import (QApplication, QDialog, QFormLayout, QFrame, QHBoxLayout,
                               QLabel, QListWidget, QListWidgetItem, QMenu, QPlainTextEdit,
                               QPushButton, QScrollArea, QSizePolicy, QSplitter, QStackedWidget,
                               QStyle, QStyleOptionViewItem,
                               QVBoxLayout, QWidget)

from FaujaLang.media_metadata import (
    PHOTO_CAPTURE_LABEL, read_photo_capture_time, spic_display_fields, spic_metadata as _spic_metadata,
)
from FaujaLang.result_presentation import FileResultPage, ResultContent
from fauja.image_thumbnail import read_thumbnail
from fauja.result_metadata import display_file_metadata
from .property_transfer import ValueShelf, collect_file_properties
from .image_view import ZoomImageView
from .recognition_hud import RecognitionHud
from fhud.ui import create_widget


class _MediaSignals(QObject):
    ready = Signal(int, object)


class FileDetails(QFrame):
    """Preview and properties of the selected result file."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFrameShape(QFrame.Shape.NoFrame)
        self._expanded = False
        self._is_media = False
        self.fields: dict[str, str] = {}
        self._generation = 0
        self._metadata_cancelled = threading.Event()
        self.destroyed.connect(lambda: self._metadata_cancelled.set())
        self._image_source = QPixmap()
        self._recognition_mode = False
        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 0)
        title = QLabel(tr(self, "Détails"), self)
        title.setStyleSheet("color:#2cecff; font-weight:700; font-size:16px")
        layout.addWidget(title)
        self.content_scroll = QScrollArea(self)
        self.content_scroll.setWidgetResizable(True)
        self.content_scroll.setFrameShape(QFrame.Shape.NoFrame)
        self.content_scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.content_scroll.setStyleSheet("background:#09243a; border:0;")
        self.content_scroll.viewport().installEventFilter(self)
        self.content = QWidget(self.content_scroll)
        self.recognition_hud = RecognitionHud(self.content)
        self.recognition_hud.hide()
        self.preview = QStackedWidget(self.content)
        self.preview.setFixedHeight(180)
        self.preview.setStyleSheet("background-color:#09243a; border:0;")
        self.image_preview = QLabel()
        self.image_preview.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.image_preview.setAccessibleName(tr(self, "Aperçu du fichier sélectionné"))
        self.image_preview.setStyleSheet("background-color:#09243a;")
        self.image_scroll = ZoomImageView(self.image_preview, self.preview)
        self.image_scroll.outer_scroll = self.content_scroll
        self.image_scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.image_scroll.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.image_scroll.image_resized.connect(self._size_content)
        self.preview.addWidget(self.image_scroll)
        self.video_page = QWidget(self.preview)
        video_layout = QVBoxLayout(self.video_page)
        video_layout.setContentsMargins(0, 0, 0, 0)
        self.video = QVideoWidget(self.video_page)
        self.video.installEventFilter(self)
        video_layout.addWidget(self.video, 1)
        controls = QHBoxLayout()
        self.play_button = QPushButton(tr(self, "Lire"), self.video_page)
        self.stop_button = QPushButton(tr(self, "Arrêter"), self.video_page)
        controls.addWidget(self.play_button)
        controls.addWidget(self.stop_button)
        video_layout.addLayout(controls)
        self.preview.addWidget(self.video_page)
        self.preview_message = QLabel(tr(self, "Sélectionnez un fichier."), self.preview)
        self.preview_message.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.preview_message.setWordWrap(True)
        self.preview_message.setStyleSheet("color:#a6dce8")
        self.preview.addWidget(self.preview_message)
        self.preview.setCurrentWidget(self.preview_message)
        self.audio = QAudioOutput(self)
        self.player = QMediaPlayer(self)
        self.player.setAudioOutput(self.audio)
        self.player.setVideoOutput(self.video)
        self.play_button.clicked.connect(self.player.play)
        self.stop_button.clicked.connect(self.player.stop)
        self.player.errorOccurred.connect(self._video_error)

        self.field_widget = QWidget(self.content)
        self.field_widget.setStyleSheet("background-color:#09243a;")
        self.field_layout = QFormLayout(self.field_widget)
        self.field_layout.setContentsMargins(0, 8, 0, 0)
        self.field_layout.setSpacing(9)
        self.content_scroll.setWidget(self.content)
        layout.addWidget(self.content_scroll, 1)
        self.setObjectName("fileDetails")
        self.setStyleSheet("background-color:#09243a; border:0;")
        palette = self.palette()
        palette.setColor(QPalette.ColorRole.Window, QColor("#09243a"))
        self.setPalette(palette)
        self.setAutoFillBackground(True)
        self._details_signals = _MediaSignals()
        self._details_signals.ready.connect(self._apply_details)

    def set_expanded(self, expanded: bool) -> None:
        self._expanded = expanded
        self.recognition_hud.set_beside_editor(expanded)
        large = expanded and self._is_media
        self.image_scroll.fit_height = 560 if large else 180
        self.preview.setFixedHeight(self.image_scroll.fit_height)
        self.image_scroll.refresh()
        self.content_scroll.verticalScrollBar().setValue(0)
        self._size_content()

    def _size_content(self) -> None:
        if not hasattr(self, "field_layout"):
            return
        width = max(1, self.content_scroll.viewport().width())
        if self._recognition_mode:
            height = max(self.recognition_hud.layout().minimumSize().height(),
                         self.recognition_hud.layout().heightForWidth(width),
                         self.content_scroll.viewport().height())
            self.content.setMinimumHeight(height)
            self.content.resize(width, height)
            self.recognition_hud.setGeometry(0, 0, width, height)
            return
        self.field_layout.invalidate()
        fields_height = max(self.field_layout.heightForWidth(width),
                            self.field_layout.sizeHint().height(),
                            self.field_layout.minimumSize().height())
        if self.preview.currentWidget() is self.image_scroll and not self._image_source.isNull():
            image_size = self.image_preview.pixmap().size()
            self.preview.setFixedHeight(image_size.height())
            width = max(width, image_size.width())
            self.content.setMinimumWidth(image_size.width())
            self.content_scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        else:
            self.content.setMinimumWidth(0)
        height = self.preview.minimumHeight() + fields_height + 6
        self.content.setMinimumHeight(height)
        self.content.resize(width, max(height, self.content_scroll.viewport().height()))
        self.preview.setGeometry(0, 0, width, self.preview.minimumHeight())
        self.field_widget.setGeometry(0, self.preview.height() + 6, width, fields_height)

    def show_path(self, path: Path | None) -> None:
        self._metadata_cancelled.set()
        self._metadata_cancelled = threading.Event()
        self._recognition_mode = False
        self.recognition_hud.hide()
        self.preview.show()
        self.field_widget.show()
        self._generation += 1
        generation = self._generation
        self.player.stop()
        self._image_source = QPixmap()
        self.image_scroll.set_source(self._image_source)
        self.content_scroll.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        self._is_media = False
        self.set_expanded(self._expanded)
        if path is None:
            self.preview_message.setText(tr(self, "Sélectionnez un fichier."))
            self.preview.setCurrentWidget(self.preview_message)
            self._set_fields({})
            return
        fields = display_file_metadata(path, dimensions=False)
        self._set_fields(fields)
        if "Type" not in fields:
            self.preview_message.setText(tr(self, 'Fichier indisponible : {}', path.name))
            self.preview.setCurrentWidget(self.preview_message)
            return
        media_type = fields["Type"]
        self._is_media = media_type.startswith(("image/", "video/"))
        self.set_expanded(self._expanded)
        if media_type.startswith("video/"):
            self.player.setSource(QUrl.fromLocalFile(str(path)))
            self.preview.setCurrentWidget(self.video_page)
        else:
            self.preview_message.setText(tr(self, "Aperçu indisponible") if not media_type.startswith("image/")
                                         else tr(self, "Chargement de l'aperçu…"))
            self.preview.setCurrentWidget(self.preview_message)
        if media_type.startswith(("image/", "video/")):
            threading.Thread(target=self._read_media,
                             args=(path, media_type, generation, self._metadata_cancelled),
                             daemon=True).start()

    def show_recognition(self, content: ResultContent) -> None:
        """Show both photos and the identity form in the selected-result inspector."""
        self._metadata_cancelled.set()
        self._generation += 1
        self.player.stop()
        self._recognition_mode = True
        self.image_scroll.set_source(QPixmap())
        self.content_scroll.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        self.preview.hide()
        self.field_widget.hide()
        self.fields = dict(content.metadata) or {"Nom": content.text}
        self.recognition_hud.show_content(content)
        self.recognition_hud.show()
        if content.path is None:
            self.preview_message.setText(tr(self, "Photo indisponible"))
        self._size_content()

    def _read_media(self, path: Path, media_type: str, generation: int,
                    cancelled: threading.Event) -> None:
        ready = self._details_signals.ready
        if media_type.startswith("image/"):
            reader = QImageReader(str(path))
            reader.setAutoTransform(True)
            dimensions = reader.size()
            if dimensions.isValid():
                reader.setScaledSize(dimensions.scaled(QSize(1600, 1600),
                                                       Qt.AspectRatioMode.KeepAspectRatio))
            image = reader.read()
            capture = read_photo_capture_time(path) if not cancelled.is_set() else None
            try:
                ready.emit(generation, {"image": image, "dimensions": dimensions, "capture_time": capture})
            except RuntimeError:
                return
            try:
                metadata = _spic_metadata(path, cancelled)
            except (OSError, ValueError, RuntimeError):
                return
            if not metadata or cancelled.is_set():
                return
            try:
                ready.emit(generation, {"spic": metadata})
            except RuntimeError:
                return
        else:
            try:
                from FaujaLang.media_metadata import video_duration
                duration = video_duration(path)
            except (OSError, ValueError):
                return
            try:
                ready.emit(generation, {"duration": duration})
            except RuntimeError:
                return

    def _apply_details(self, generation: int, payload: dict) -> None:
        if generation != self._generation:
            return
        if "image" in payload:
            image = payload["image"]
            if image.isNull():
                self.preview_message.setText(tr(self, "Aperçu indisponible"))
            else:
                self._image_source = QPixmap.fromImage(image)
                # Reserve a fixed gutter while the photo and its fields share the viewport.
                # Otherwise a scrollbar can alternate as the fitted photo changes height.
                self.content_scroll.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOn)
                self.preview.setCurrentWidget(self.image_scroll)
                self.image_scroll.set_source(self._image_source)
            dimensions = payload["dimensions"]
            if dimensions.isValid():
                self.fields["Dimensions"] = f"{dimensions.width()} × {dimensions.height()} px"
            if payload.get("capture_time") is not None:
                self.fields[PHOTO_CAPTURE_LABEL] = payload["capture_time"]
        if "duration" in payload:
            self.fields["Durée"] = f"{payload['duration']:.1f} s"
        if "spic" in payload:
            self.fields.update(spic_display_fields(payload["spic"]))
        self._set_fields(self.fields)

    def _set_fields(self, fields: dict[str, str]) -> None:
        self.fields = dict(fields)
        while self.field_layout.rowCount():
            self.field_layout.removeRow(0)
        for name, value in self.fields.items():
            heading = QLabel(tr(self, name), self.field_widget)
            heading.setTextFormat(Qt.TextFormat.PlainText)
            heading.setStyleSheet("color:#2cecff; font-weight:700")
            item = QLabel(value, self.field_widget)
            item.setTextFormat(Qt.TextFormat.PlainText)
            item.setWordWrap(True)
            item.setSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Preferred)
            item.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
            item.setStyleSheet("color:#d7eaf5")
            self.field_layout.addRow(heading, item)
            # Measure the rows now rather than waiting for Qt's queued show events.
            heading.show()
            item.show()
        self._size_content()

    def _resize_preview(self) -> None:
        self.image_scroll.refresh()

    def _video_error(self, _error, message: str) -> None:
        if self.preview.currentWidget() is self.video_page:
            self.preview_message.setText(tr(self, 'Vidéo illisible : {}', message))
            self.preview.setCurrentWidget(self.preview_message)

    def eventFilter(self, watched, event):
        if watched is self.content_scroll.viewport() and event.type() == QEvent.Type.Resize:
            self._size_content()
            # The viewport may lose width when its vertical scrollbar is laid out.
            QTimer.singleShot(0, self.image_scroll, self.image_scroll.refresh)
        if watched is self.video and event.type() == QEvent.Type.Wheel:
            scroll = self.content_scroll.verticalScrollBar()
            scroll.setValue(scroll.value() - event.angleDelta().y())
            event.accept()
            return True
        return super().eventFilter(watched, event)

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self._size_content()
        self._resize_preview()

    def hideEvent(self, event):
        self.player.stop()
        super().hideEvent(event)


class FileMosaic(QFrame):
    """Liste de grands icônes limitée aux chemins renvoyés par un script."""

    def __init__(self, parent=None, *, value_shelf: ValueShelf | None = None):
        super().__init__(parent)
        self.value_shelf = value_shelf if value_shelf is not None else ValueShelf()
        self._recognition: ResultContent | None = None
        self._active_path = None
        self.setFrameShape(QFrame.Shape.NoFrame)
        self.setStyleSheet("background-color:#07182b; border:0;")
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        splitter = QSplitter(Qt.Orientation.Horizontal, self)
        splitter.setObjectName("result_file_splitter")
        splitter.setStyleSheet(
            "QSplitter { background:#07182b; border:0; }"
            "QSplitter::handle { background:#123047; border:0; }")
        self.file_splitter = splitter
        self.files = QListWidget(self)
        self.files.setFrameShape(QFrame.Shape.NoFrame)
        self.files.setViewMode(QListWidget.ViewMode.IconMode)
        self.files.setFlow(QListWidget.Flow.LeftToRight)
        self.files.setResizeMode(QListWidget.ResizeMode.Adjust)
        self.files.setMovement(QListWidget.Movement.Static)
        self.files.setWrapping(True)
        self.files.setWordWrap(True)
        self.files.setIconSize(QSize(96, 96))
        self.files.setGridSize(QSize(155, 145))
        self.files.viewport().installEventFilter(self)
        self.files.installEventFilter(self)
        self.files.itemClicked.connect(lambda _: self._activate_selected_path())
        self.files.itemActivated.connect(lambda _: self._activate_selected_path())
        self.files.viewport().setStyleSheet("background:#07182b; border:0;")
        self.files.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self.files.customContextMenuRequested.connect(self._show_copy_menu)
        self.files.setAccessibleName(tr(self, "Fichiers du résultat"))
        self.files.setStyleSheet(
            "QListWidget { background:#07182b; color:#d7eaf5; border:0; outline:0; }"
            "QListWidget::item:selected { background:#123f57; border:1px solid #00e5ff; }"
        )
        self.status = QLabel("", self)
        self.status.setAccessibleName(tr(self, "Fichier sélectionné"))
        self.status.setStyleSheet("color:#a6dce8; background:transparent")
        splitter.addWidget(self.files)
        self.details = FileDetails(splitter)
        self.details.setMinimumWidth(230)
        splitter.addWidget(self.details)
        self.details.hide()
        splitter.setStretchFactor(0, 1)
        splitter.setStretchFactor(1, 0)
        splitter.setSizes([600, 360])
        layout.addWidget(splitter, 1)
        layout.addWidget(self.status)
        self.files.itemSelectionChanged.connect(self._update_selection)
        self._thumbnail_state = [0]
        self._thumbnail_signals = _MediaSignals()
        self._thumbnail_signals.ready.connect(self._apply_thumbnail)
        self._placeholder_icon = self.style().standardIcon(QStyle.StandardPixmap.SP_FileIcon)
        self._paths: tuple[Path, ...] = ()
        self._page_index = 0
        self.page_size = 48
        self.thumbnail_min = 64
        self.thumbnail_max = 192
        self.pagination = QWidget(self)
        navigation = QHBoxLayout(self.pagination)
        navigation.setContentsMargins(0, 0, 0, 0)
        self.previous_page = create_widget("button", {"text": tr(self, "Précédent")}, self.pagination)
        self.page_label = create_widget("label", {"text": ""}, self.pagination)
        self.next_page = create_widget("button", {"text": tr(self, "Suivant")}, self.pagination)
        self.previous_page.setAccessibleName(tr(self, "Page précédente des résultats"))
        self.next_page.setAccessibleName(tr(self, "Page suivante des résultats"))
        navigation.addWidget(self.previous_page)
        navigation.addWidget(self.page_label, 1)
        navigation.addWidget(self.next_page)
        layout.addWidget(self.pagination)
        self.previous_page.clicked.connect(lambda: self._change_page(-1))
        self.next_page.clicked.connect(lambda: self._change_page(1))
        self._update_pagination()

    def set_details_host(self, host: QWidget | None, *, expanded: bool = False) -> None:
        """Move only the selected-file inspector, keeping the mosaic in place."""
        target = host if host is not None else self.file_splitter
        self.details.set_expanded(expanded)
        if self.details.parent() is target:
            return
        self.details.hide()
        self.details.setParent(target)
        if host is None:
            self.file_splitter.addWidget(self.details)
            self.file_splitter.setStretchFactor(0, 1)
            self.file_splitter.setStretchFactor(1, 0)
        else:
            self.details.setGeometry(host.rect())
        self.details.setVisible(bool(self.files.selectedItems()))

    def copy_menu(self, path: Path) -> QMenu:
        menu = QMenu(self)
        for item in collect_file_properties(path):
            action = menu.addAction(tr(self, 'Copier {}', item.name))
            action.triggered.connect(lambda _checked=False, value=item: self._copy_value(value))
        return menu

    def _copy_value(self, value) -> None:
        self.value_shelf.add(value)
        QApplication.clipboard().setText(value.text)

    def _show_copy_menu(self, point) -> None:
        item = self.files.itemAt(point)
        if item is None:
            return
        self.files.setCurrentItem(item)
        self._activate_selected_path()
        path = item.data(Qt.ItemDataRole.UserRole)
        if path is not None:
            self.copy_menu(path).exec(self.files.viewport().mapToGlobal(point))

    def apply_preferences(self, preferences) -> None:
        selected = self.selected_path()
        self.page_size = preferences.page_size
        self.thumbnail_min = preferences.thumbnail_min
        self.thumbnail_max = preferences.thumbnail_max
        size = preferences.thumbnail_initial
        self.files.setIconSize(QSize(size, size))
        self.files.setGridSize(QSize(size + 59, size + 49))
        if self._recognition is None:
            self._page_index = self._paths.index(selected) // self.page_size if selected in self._paths else 0
            self._render_page()

    def set_files(self, paths: tuple[Path, ...]) -> None:
        self._recognition = None
        selected = self.selected_path()
        preserve = bool(paths) and len(paths) == len(self._paths) and set(paths) == set(self._paths)
        if not preserve:
            self._active_path = None
        self._paths = tuple(paths)
        self._page_index = paths.index(selected) // self.page_size if preserve and selected in paths else 0
        self.pagination.show()
        self._render_page()

    def append_files(self, paths: tuple[Path, ...]) -> None:
        """Add discovered paths without loading thumbnails on other pages."""
        old_count = len(self._paths)
        self._paths += paths
        if old_count < (self._page_index + 1) * self.page_size:
            self._render_page()
        else:
            self._update_pagination()

    def _update_pagination(self) -> None:
        page = FileResultPage(self._paths, self.page_size, self._page_index)
        self.previous_page.setEnabled(page.can_move(-1))
        self.next_page.setEnabled(page.can_move(1))
        self.page_label.setText(page.label)

    def _change_page(self, delta: int) -> None:
        if FileResultPage(self._paths, self.page_size, self._page_index).can_move(delta):
            self._page_index += delta
            self._active_path = None
            self._render_page()

    def focus_first_result(self) -> None:
        if self._page_index:
            self._change_page(-self._page_index)
        self.files.setCurrentRow(0)
        self.files.setFocus()

    def _render_page(self) -> None:
        selected = self.selected_path()
        paths = FileResultPage(self._paths, self.page_size, self._page_index).items
        self._thumbnail_state[0] += 1
        self.files.blockSignals(True)
        self.files.clear()
        for path in paths:
            item = QListWidgetItem(self._placeholder_icon, path.name)
            item.setData(Qt.ItemDataRole.UserRole, path)
            item.setToolTip(str(path))
            self.files.addItem(item)
        if selected in paths:
            self.files.setCurrentRow(paths.index(selected))
        self.files.blockSignals(False)
        if paths:
            if selected not in paths:
                self.files.setCurrentRow(0)
        else:
            self._update_selection()
            self.status.setText(tr(self, "Aucun fichier trouvé."))
        self._load_thumbnails(paths, self._thumbnail_state[0])
        self._update_pagination()

    def set_recognition(self, content: ResultContent) -> None:
        self._active_path = None
        self.pagination.hide()
        self._paths = ()
        self._thumbnail_state[0] += 1
        self._recognition = content
        self.files.clear()
        icon = self.style().standardIcon(QStyle.StandardPixmap.SP_FileDialogInfoView)
        item = QListWidgetItem(icon, content.text)
        item.setData(Qt.ItemDataRole.UserRole, content.path)
        item.setToolTip(content.text)
        self.files.addItem(item)
        self.files.setCurrentRow(0)
        if content.path is not None:
            self._load_thumbnails((content.path,), self._thumbnail_state[0])

    def _load_thumbnails(self, paths: tuple[Path, ...], generation: int) -> None:
        images = [(index, path) for index, path in enumerate(paths)
                  if (mimetypes.guess_type(path.name)[0] or "").startswith("image/")]
        if not images:
            return
        state = self._thumbnail_state
        ready = self._thumbnail_signals.ready
        size = self.thumbnail_max

        def decode():
            for index, path in images:
                if generation != state[0]:
                    return
                image = read_thumbnail(path, size, size)
                if not image.isNull():
                    try:
                        ready.emit(generation, (index, image))
                    except RuntimeError:
                        return

        threading.Thread(target=decode, daemon=True).start()

    def _apply_thumbnail(self, generation: int, payload) -> None:
        index, image = payload
        if generation == self._thumbnail_state[0] and index < self.files.count():
            self.files.item(index).setIcon(QIcon(QPixmap.fromImage(image)))

    def eventFilter(self, watched, event):
        if (watched is self.files and event.type() == QEvent.Type.KeyRelease
                and event.key() in (Qt.Key.Key_Left, Qt.Key.Key_Right, Qt.Key.Key_Up, Qt.Key.Key_Down,
                                    Qt.Key.Key_PageUp, Qt.Key.Key_PageDown, Qt.Key.Key_Home,
                                    Qt.Key.Key_End, Qt.Key.Key_Space)):
            self._activate_selected_path()
        if (watched is self.files.viewport()
                and event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and not self.file_at(event.position().toPoint())):
            self.files.clearSelection()
            self._active_path = None
            return True
        if watched is self.files.viewport() and event.type() == event.Type.Wheel \
                and event.modifiers() & Qt.KeyboardModifier.ControlModifier:
            delta = event.angleDelta().y()
            if delta:
                size = self.files.iconSize().width()
                size = max(self.thumbnail_min, min(self.thumbnail_max, size + (16 if delta > 0 else -16)))
                self.files.setIconSize(QSize(size, size))
                self.files.setGridSize(QSize(size + 59, size + 49))
                event.accept()
                return True
        return super().eventFilter(watched, event)

    def selected_path(self) -> Path | None:
        selected = self.files.selectedItems()
        return selected[0].data(Qt.ItemDataRole.UserRole) if selected else None

    def _activate_selected_path(self) -> None:
        self._active_path = self.selected_path()

    def active_path(self) -> Path | None:
        path = self.selected_path()
        return path if path == self._active_path else None

    def file_at(self, position) -> bool:
        if not self.files.viewport().rect().contains(position):
            return False
        item = self.files.itemAt(position)
        if item is None:
            return False
        option = QStyleOptionViewItem()
        self.files.initViewItemOption(option)
        self.files.itemDelegate().initStyleOption(option, self.files.indexFromItem(item))
        option.rect = self.files.visualItemRect(item)
        style = self.files.style()
        icon = style.subElementRect(QStyle.SubElement.SE_ItemViewItemDecoration,
                                    option, self.files)
        label = style.subElementRect(QStyle.SubElement.SE_ItemViewItemText,
                                     option, self.files)
        label_width = min(label.width(), self.files.fontMetrics().horizontalAdvance(
            item.text()) + 8)
        center = label.center().x()
        label.setLeft(center - label_width // 2)
        label.setWidth(label_width)
        return icon.contains(position) or label.contains(position)

    def _update_status(self) -> None:
        path = self.selected_path()
        if path is None:
            self.status.setText(tr(self, "Aucun fichier sélectionné."))
            return
        self.status.setText(str(path) if path.is_file()
                            else tr(self, 'Fichier indisponible : {}', path.name))

    def _update_selection(self) -> None:
        if self._recognition is not None:
            selected = bool(self.files.selectedItems())
            self.status.setText(self._recognition.text if selected else tr(self, "Aucun résultat sélectionné."))
            if selected:
                self.details.show_recognition(self._recognition)
            else:
                self.details.show_path(None)
            self.details.setVisible(selected)
            return
        path = self.selected_path()
        self._update_status()
        self.details.show_path(path)
        self.details.setVisible(path is not None)


class ResultView(QWidget):
    """Vue réutilisable d'un résultat, intégrée ou dans une fenêtre libre."""

    def __init__(self, parent=None, *, value_shelf: ValueShelf | None = None):
        super().__init__(parent)
        self.setStyleSheet("background:#07182b; border:0;")
        self.mode = "empty"
        self._result_path: Path | None = None
        self._active_media_path: Path | None = None
        self._image_source = QPixmap()
        layout = QVBoxLayout(self)
        # The debugger's FHUD frame paints its caption above the result content.
        layout.setContentsMargins(0, 24, 0, 0)
        self.status = QLabel("", self)
        self.status.setAccessibleName(tr(self, "État du résultat"))
        self.status.setWordWrap(True)
        self.status.setStyleSheet("color:#a6dce8; background:transparent")
        layout.addWidget(self.status)
        self.stack = QStackedWidget(self)
        self.stack.setStyleSheet("background:#07182b; border:0;")
        layout.addWidget(self.stack, 1)

        self.message = QPlainTextEdit(self)
        self.message.setReadOnly(True)
        self.message.setAccessibleName(tr(self, "Résultat textuel"))
        self.stack.addWidget(self.message)

        self.mosaic = FileMosaic(self, value_shelf=value_shelf)
        self.stack.addWidget(self.mosaic)

        self.image = QLabel()
        self.image.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.image.setAccessibleName(tr(self, "Aperçu de l'image"))
        self.image.setMinimumSize(1, 1)
        self.image.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self.image.customContextMenuRequested.connect(
            lambda point: self._show_result_copy_menu(self.image, point))
        self.image_scroll = ZoomImageView(self.image, self.stack)
        self.stack.addWidget(self.image_scroll)

        self.video_page = QWidget(self)
        video_layout = QVBoxLayout(self.video_page)
        video_layout.setContentsMargins(0, 0, 0, 0)
        self.video = QVideoWidget(self.video_page)
        self.image.installEventFilter(self)
        self.video.installEventFilter(self)
        self.video.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self.video.customContextMenuRequested.connect(
            lambda point: self._show_result_copy_menu(self.video, point))
        self.video.setAccessibleName(tr(self, "Aperçu de la vidéo"))
        video_layout.addWidget(self.video, 1)
        controls = QHBoxLayout()
        self.play_button = QPushButton(tr(self, "Lire"), self.video_page)
        self.stop_button = QPushButton(tr(self, "Arrêter"), self.video_page)
        self.play_button.setAccessibleName(tr(self, "Lire la vidéo"))
        self.stop_button.setAccessibleName(tr(self, "Arrêter la vidéo"))
        controls.addWidget(self.play_button)
        controls.addWidget(self.stop_button)
        controls.addStretch(1)
        video_layout.addLayout(controls)
        self.stack.addWidget(self.video_page)
        self.audio = QAudioOutput(self)
        self.player = QMediaPlayer(self)
        self.player.setAudioOutput(self.audio)
        self.player.setVideoOutput(self.video)
        self.play_button.clicked.connect(self.player.play)
        self.stop_button.clicked.connect(self.player.stop)
        self.player.errorOccurred.connect(self._video_error)
        self.show_content(ResultContent("empty", tr(self, "Aucune sortie")))

    def show_content(self, content: ResultContent) -> None:
        self._stop_video()
        if self.mode != content.kind or self._result_path != content.path:
            self._active_media_path = None
        self.mode = content.kind
        self._result_path = content.path if content.kind in {"image", "video", "recognition"} else None
        self.status.setText("")
        self.status.setToolTip("")
        if content.kind == "recognition":
            self.mosaic.set_recognition(content)
            self.stack.setCurrentWidget(self.mosaic)
            return
        if content.kind == "files":
            self.status.setText(content.text)
            self.status.setToolTip("\n".join(f"{name}: {value}" for name, value in content.metadata))
            self.mosaic.set_files(content.paths)
            self.stack.setCurrentWidget(self.mosaic)
            return
        if content.kind == "image" and content.path is not None:
            reader = QImageReader(str(content.path))
            dimensions = reader.size()
            if dimensions.isValid() and (dimensions.width() > 1600 or dimensions.height() > 1600):
                reader.setScaledSize(dimensions.scaled(QSize(1600, 1600),
                                                       Qt.AspectRatioMode.KeepAspectRatio))
            self._image_source = QPixmap.fromImage(reader.read())
            if not self._image_source.isNull():
                self.stack.setCurrentWidget(self.image_scroll)
                self.image_scroll.set_source(self._image_source)
                self._resize_image()
                return
            self.mode = "error"
            self.status.setText(tr(self, 'Image indisponible : {}', content.path))
        if content.kind == "video" and content.path is not None:
            if content.path.is_file():
                self.player.setSource(QUrl.fromLocalFile(str(content.path)))
                self.stack.setCurrentWidget(self.video_page)
                return
            self.mode = "error"
            self.status.setText(tr(self, 'Vidéo indisponible : {}', content.path))
        self.message.setPlainText(content.text or self.status.text() or tr(self, "Aucune sortie"))
        self.stack.setCurrentWidget(self.message)

    def active_path(self) -> Path | None:
        if self.mode in {"files", "recognition"}:
            return self.mosaic.active_path()
        if self.mode in {"image", "video"}:
            return self._active_media_path
        return None

    def eventFilter(self, watched, event):
        if (watched in (self.image, self.video) and event.type() == QEvent.Type.MouseButtonPress
                and event.button() in (Qt.MouseButton.LeftButton, Qt.MouseButton.RightButton)):
            self._active_media_path = self._result_path
        return super().eventFilter(watched, event)

    def copy_menu(self) -> QMenu | None:
        if self._result_path is None:
            return None
        return self.mosaic.copy_menu(self._result_path)

    def _show_result_copy_menu(self, widget, point) -> None:
        menu = self.copy_menu()
        if menu is not None:
            menu.exec(widget.mapToGlobal(point))

    def mark_running(self) -> None:
        """Clear a recognized identity before the next permission check or scan."""
        if self.mode == "recognition":
            self.show_content(ResultContent("recognition", tr(self, "Reconnaissance en cours")))
            self.status.setText(tr(self, "Exécution en cours…"))
        else:
            self.status.setText(tr(self, "Exécution en cours… résultat précédent conservé"))

    def mark_failure(self, message: str) -> None:
        """Discard recognition pixels and metadata on failure, including revocation."""
        if self.mode == "recognition":
            self.show_content(ResultContent("recognition", tr(self, "Reconnaissance indisponible")))
            self.status.setText(message)
        else:
            self.status.setText(tr(self, 'Résultat antérieur · {}', message))

    def _video_error(self, _error, message: str) -> None:
        if self.mode == "video":
            self.status.setText(tr(self, 'Vidéo illisible : {}', message))

    def _stop_video(self) -> None:
        self.player.stop()

    def _resize_image(self) -> None:
        self.image_scroll.refresh()

    def resizeEvent(self, event):
        super().resizeEvent(event)
        if self.mode == "image":
            self._resize_image()

    def hideEvent(self, event):
        self._stop_video()
        super().hideEvent(event)


class DetachedResultWindow(QDialog):
    """Fenêtre de résultat liée à un document ouvert."""

    closed = Signal()

    def __init__(self, title: str, view: ResultView, parent=None):
        super().__init__(parent, Qt.WindowType.Window)
        self.setWindowTitle(tr(self, 'Résultat · {}', title))
        self.setMinimumSize(520, 360)
        self.resize(850, 600)
        layout = QVBoxLayout(self)
        layout.addWidget(view)

    def closeEvent(self, event):
        self.closed.emit()
        super().closeEvent(event)
