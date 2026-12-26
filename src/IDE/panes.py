# SPDX-License-Identifier: MPL-2.0
"""Disposition redimensionnable des trois zones de l'IDE."""

from PySide6.QtCore import QEvent, QObject, Qt
from PySide6.QtWidgets import QFrame, QSplitter, QWidget
from fhud.ui import create_widget
from fauja import __version__


class IdePanes(QObject):
    """Relie les composants FHUD existants à deux séparations Qt invisibles."""

    def __init__(self, window):
        super().__init__(window)
        self.window = window
        self.surface = window.surface
        nodes = window.nodes
        nodes["debug_divider"].hide()
        self.version_label = create_widget("label", {
            "text": __version__, "accessible_name": "Version de FAUJA",
        }, self.surface)
        self.version_label.setObjectName("ide_version")
        self.version_label.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
        self.version_label.setStyleSheet(
            "font-size:16px; font-weight:500; color:#b6d2e2; background:transparent; border:0;")
        self.version_label.setToolTip("Version et numéro de build de FAUJA")
        self.version_label.show()
        self.sidebar = QWidget()
        self.editor_area = QWidget()
        self.sidebar.setMinimumWidth(170)
        self.editor_area.setMinimumHeight(240)
        nodes["debug_frame"].setMinimumHeight(150)
        window.setMinimumSize(900, 650)

        self.horizontal = QSplitter(Qt.Orientation.Horizontal, self.surface)
        self.vertical = QSplitter(Qt.Orientation.Vertical)
        for splitter, width in ((self.horizontal, 20), (self.vertical, 14)):
            splitter.setHandleWidth(width)
            splitter.setChildrenCollapsible(False)
            splitter.setStyleSheet("QSplitter::handle { background:transparent; border:0; }")

        self.sidebar_splitter = QSplitter(Qt.Orientation.Vertical, self.sidebar)
        self.sidebar_splitter.setHandleWidth(14)
        self.sidebar_splitter.setChildrenCollapsible(False)
        self.sidebar_splitter.setStyleSheet("QSplitter::handle { background:transparent; border:0; }")
        self.lower_frame = QFrame(self.sidebar)
        self.lower_frame.setObjectName("sidebar_lower_frame")
        self.lower_frame.setStyleSheet(
            "QFrame#sidebar_lower_frame { background:#07182b; border:1px solid #267196;"
            " border-radius:6px; }")

        from .sidebar import SidebarCatalog
        self.sidebar_catalog = SidebarCatalog(self, nodes["source"], window.ide_session.catalog)
        self.sidebar_catalog.tabs.setMinimumHeight(210)
        self.lower_frame.setMinimumHeight(280)
        self.sidebar_splitter.addWidget(self.sidebar_catalog.tabs)
        self.sidebar_splitter.addWidget(self.lower_frame)
        self.sidebar_tabs = self.sidebar_catalog.tabs
        self.explorer_page = self.sidebar_catalog.explorer_page
        self.keyword_details = self.sidebar_catalog.details
        self.search_input = self.sidebar_catalog.search_input
        self.search_results = self.sidebar_catalog.search_results
        nodes["explorer_title"].hide()
        for name in ("explorer_hint", "files", "sidebar_hint"):
            nodes[name].setParent(self.explorer_page)
            nodes[name].show()
        nodes["sidebar_hint"].hide()
        self.editor_splitter = QSplitter(Qt.Orientation.Horizontal, self.editor_area)
        self.editor_splitter.setHandleWidth(14)
        self.editor_splitter.setChildrenCollapsible(False)
        self.editor_splitter.setStyleSheet(
            "QSplitter::handle { background:#0c2b42; border-left:1px solid #267196;"
            " border-right:1px solid #267196; }")
        self.code_area = QWidget(self.editor_splitter)
        self.preview_host = QWidget(self.editor_splitter)
        self.preview_host.setObjectName("side_result_preview")
        self.preview_host.setStyleSheet("background:#07182b; border:1px solid #267196;")
        self.editor_splitter.addWidget(self.code_area)
        self.editor_splitter.addWidget(self.preview_host)
        self.editor_splitter.handle(1).setCursor(Qt.CursorShape.SizeHorCursor)
        self.editor_splitter.handle(1).setAccessibleName("Redimensionner l’éditeur et l’aperçu")
        self.preview_host.hide()
        for name in ("script_tabs", "source"):
            nodes[name].setParent(self.code_area)
            nodes[name].show()

        self.debug_splitter = QSplitter(Qt.Orientation.Horizontal)
        self.debug_splitter.setHandleWidth(14)
        self.debug_splitter.setChildrenCollapsible(False)
        self.debug_splitter.setStyleSheet("QSplitter::handle { background:transparent; border:0; }")
        self.debug_preview_host = QWidget(self.debug_splitter)
        self.debug_preview_host.setObjectName("debug_result_preview")
        self.debug_preview_host.setMinimumWidth(240)
        self.debug_preview_host.setStyleSheet(
            "background:#09243a; border:1px solid #267196;")
        self.debug_splitter.addWidget(nodes["debug_frame"])
        self.debug_splitter.addWidget(self.debug_preview_host)
        self.debug_splitter.setStretchFactor(0, 1)
        self.debug_splitter.setStretchFactor(1, 0)
        self.debug_preview_host.hide()
        self.vertical.addWidget(self.editor_area)
        self.vertical.addWidget(self.debug_splitter)
        self.horizontal.addWidget(self.sidebar)
        self.horizontal.addWidget(self.vertical)
        self.horizontal.handle(1).setCursor(Qt.CursorShape.SizeHorCursor)
        self.horizontal.handle(1).setAccessibleName("Redimensionner l'explorateur")
        self.vertical.handle(1).setCursor(Qt.CursorShape.SizeVerCursor)
        self.vertical.handle(1).setAccessibleName("Redimensionner le code et le débogueur")

        moved = {nodes[name] for name in (
            "explorer_title", "explorer_hint", "files", "sidebar_hint",
            "script_tabs", "source", "debug_frame",
        )}
        manager = window.anchor_managers[self.surface]
        manager.items = [item for item in manager.items
                         if item[0] not in moved
                         and item[0] not in (nodes["status"], nodes["position"])]

        self.surface.installEventFilter(self)
        self.sidebar.installEventFilter(self)
        self.sidebar_catalog.tabs.installEventFilter(self)
        self.lower_frame.installEventFilter(self)
        self.editor_area.installEventFilter(self)
        self.code_area.installEventFilter(self)
        self.preview_host.installEventFilter(self)
        self.debug_preview_host.installEventFilter(self)
        self._position_outer()
        self.horizontal.setSizes([170, 1038])
        self.vertical.setSizes([463, 260])
        self.sidebar_splitter.setSizes([390, 310])
        self.horizontal.show()
        self._position_sidebar()
        self._position_editor()

    def eventFilter(self, watched, event):
        if event.type() == QEvent.Type.Resize:
            if watched is self.surface:
                self._position_outer()
            elif watched is self.sidebar:
                self._position_sidebar()
            elif watched is self.sidebar_catalog.tabs:
                self.sidebar_catalog.position()
            elif watched is self.lower_frame:
                self.sidebar_catalog.position_lower()
            elif watched is self.editor_area:
                self._position_editor()
            elif watched is self.code_area:
                self._position_code()
            elif watched in (self.preview_host, self.debug_preview_host):
                self.window.ide_session._position_result_view()
        return False

    def _position_outer(self):
        self.horizontal.setGeometry(24, 95, self.surface.width() - 48,
                                    self.surface.height() - 143)
        self.position_footer()

    def position_footer(self):
        width = max(110, self.version_label.sizeHint().width() + 8)
        self.version_label.setGeometry(self.surface.width() - 24 - width,
                                       self.surface.height() - 40, width, 26)
        position = self.window.nodes["position"]
        position_width = max(132, position.sizeHint().width() + 8)
        position.setGeometry(self.version_label.x() - 150 - position_width,
                             self.surface.height() - 40, position_width, 26)
        self.window.nodes["status"].setGeometry(
            24, self.surface.height() - 40, max(0, position.x() - 36), 26)
        self.version_label.raise_()

    def _position_sidebar(self):
        self.sidebar_splitter.setGeometry(0, 0, self.sidebar.width(), self.sidebar.height())
        self.sidebar_catalog.position()
        self.sidebar_catalog.position_lower()

    def _position_editor(self):
        self.editor_splitter.setGeometry(self.editor_area.rect())
        self._position_code()

    def _position_code(self):
        width, height = self.code_area.width(), self.code_area.height()
        self.window.nodes["script_tabs"].setGeometry(0, 0, width, 38)
        self.window.nodes["source"].setGeometry(0, 38, width, height - 38)
