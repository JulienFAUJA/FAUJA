# SPDX-License-Identifier: MPL-2.0
"""Documents ouverts et interactions de l'IDE FAUJA."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from PySide6.QtCore import QEvent, QFileSystemWatcher, QObject, QSignalBlocker, QTimer, Qt
from PySide6.QtGui import (
    QColor, QFont, QFontMetricsF, QKeySequence, QShortcut, QTextCursor, QTextDocument, QTextFormat,
)
from PySide6.QtWidgets import QApplication, QComboBox, QDialog, QHBoxLayout, QLabel, QListWidgetItem, QMenu, QPlainTextDocumentLayout, QPushButton, QTextEdit, QToolButton, QVBoxLayout, QWidget
from shiboken6 import isValid
from fhud.ui import create_widget

from FaujaLang.imports import END, PRIVATE, PUBLIC, START, TREE, TREE_ROOT, ImportError as ScriptImportError
from FaujaLang.imports import import_block, refresh_import_block, toggle_exposure
from FaujaLang.core import opens_context
from FaujaLang.environment import IdeEnvironment, config_path, default_roots, load_environment
from FaujaLang.result_presentation import FileResultPage, ResultContent, classify_result
from FaujaLang.script_library import SCRIPT_PAGE_SIZE, ScriptLibrary
from fauja import __version__ as FAUJA_VERSION
from fauja.voice_warmup import VoiceWarmup

from .panes import IdePanes
from .preferences import IdePreferences, load_preferences
from .hover import IdeHover
from .completion import ScriptCompletion
from .catalog_rows import attach_action_row
from .dialogs import ask_unsaved_changes, choose_file
from .path_picker import ScriptPathPicker
from .saved_values import value_at_code_position
from .atomic_file import write_text as write_atomic_text
from .tab_chrome import EditorOutline, add_close_button
from .syntax import FaujaHighlighter
from .result_view import DetachedResultWindow, ResultView
from .property_transfer import ValueShelf
from .i18n import Translations
from .language import STARTUP_EXAMPLES, language_settings, save_language, preferred_name


@dataclass(eq=False)
class ScriptDocument:
    document: QTextDocument
    name: str
    saved_source: str
    path: Path | None = None
    cursor_position: int = 0
    output: str = "Le résultat de l'exécution apparaîtra ici."
    diagnostics: str = "Aucun diagnostic"
    result_content: ResultContent | None = None
    result_view: ResultView | None = None
    result_dialog: DetachedResultWindow | None = None
    chatgpt_preview: str | None = None
    untitled_number: int = 0
    default_output: bool = True
    default_diagnostics: bool = True

    @property
    def dirty(self) -> bool:
        return self.document.toPlainText() != self.saved_source

    @property
    def label(self) -> str:
        return ("* " if self.dirty else "") + self.name


class IdeSession(QObject):
    def __init__(self, window, *, scripts_dir: Path | None = None,
                 environment_path: Path | None = None, community=None):
        super().__init__(window)
        self.window = window
        window.ide_session = self
        self.community = community
        self.editor = window.nodes["source"]
        self.voice_warmup = VoiceWarmup()
        self.editor.textChanged.connect(self._prepare_voice)
        window.destroyed.connect(self.voice_warmup.close)
        self.tabs = window.nodes["script_tabs"]
        self.files = window.nodes["files"]
        self.environment_path = environment_path or config_path()
        self.preferences_path = self.environment_path.with_name("ide-preferences.json")
        self._layout_defaults_pending = not window.isVisible()
        self.preferences_error = ""
        try:
            self.preferences = load_preferences(self.preferences_path)
            if community and not self.preferences_path.exists():
                # Keep all three existing tabs visible on a new installation.
                self.preferences = IdePreferences(sidebar_width=356)
        except (OSError, ValueError, TypeError) as error:
            self.preferences = IdePreferences()
            self.preferences_error = str(error)
        self.language_path = self.environment_path.with_name("ide-language.json")
        try:
            stored_language, preference = language_settings(self.language_path)
        except (OSError, ValueError, TypeError):
            stored_language, preference = None, ""
        self.language = stored_language or "FR"
        self.texts = Translations(self.language_path.parent, self.language, preference)
        if self.preferences_error:
            self.preferences_error = self.texts("Préférences illisibles : {}", self.preferences_error)
        self._language_needs_selection = stored_language is None
        self.environment_error = ""
        try:
            self.environment_config = load_environment(self.environment_path)
        except (OSError, ValueError, KeyError, TypeError) as error:
            self.environment_config = IdeEnvironment(default_roots(), {})
            self.environment_error = self.texts('Configuration IDE illisible : {}', error)
        self._scripts_dir_override = scripts_dir
        self.scripts_dir = scripts_dir or self.environment_config.root("user_scripts")
        self.files.border_overlay.hide()
        self.files.setViewportMargins(0, 0, 0, 0)
        self.documents: list[ScriptDocument] = []
        self.execution_job = None
        self.value_shelf = ValueShelf()
        self.close_pending = False
        self.close_timer = QTimer(window)
        self.close_timer.setSingleShot(True)
        self.close_timer.setInterval(10_000)
        self.close_timer.timeout.connect(self._close_wait_expired)
        self.current_index = -1
        self.untitled_count = 0
        self._zoom_wheel_delta = 0
        self._editor_font_points = 22
        self.editor_viewport = self.editor.viewport()
        self.editor_viewport.setMouseTracking(True)

        self.editor.cursorPositionChanged.connect(self._update_position)
        self.editor.installEventFilter(self)
        self.editor_viewport.installEventFilter(self)
        self.editor.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self.editor.customContextMenuRequested.connect(self._editor_menu)
        window.installEventFilter(self)
        self.tabs.clear()
        self.tabs.setTabsClosable(False)
        self.tabs.setMovable(False)
        self.tabs.tabBar().setExpanding(False)
        self.tabs.setStyleSheet(
            "QTabWidget::pane { border:0; background:transparent; }"
            "QTabBar::tab { min-height:37px; min-width:130px; padding:0 12px 0 16px; font-size:18px;"
            "margin-right:4px; color:#d7eaf5; background:#07182b;"
            "border:1px solid #267196; border-bottom:0;"
            "border-top-left-radius:6px; border-top-right-radius:6px; }"
            "QTabBar::tab:selected { color:#d7ffff; background:#07182b;"
            "border-color:#00e5ff; border-bottom:0; }"
            "QTabBar::tab:hover { color:#ffffff; background:#123047; border-color:#70f5ff; }"
        )
        self._apply_editor_font()
        self.editor_outline = EditorOutline(self.editor, self.tabs)
        from FaujaLang.personal_builtins import BuiltinProfile, load_catalog
        self.builtin_profile = BuiltinProfile()
        self.catalog, builtin_error = load_catalog(self.builtin_profile)
        from FaujaLang.extensions import ExtensionStore
        from FaujaLang.vision import profile
        self.module_store = community.store if community else ExtensionStore(profile())
        self.catalog = self._with_modules(self.catalog)
        if builtin_error:
            window.nodes["status"].setText(builtin_error)
        initial = self.editor.document()
        # Only localize the unmodified example embedded in the generated FHUD view.
        is_startup_example = initial.toPlainText() == window.node_specs["source"]["properties"].get("text")
        self._startup_example_source = STARTUP_EXAMPLES[self.language]
        if is_startup_example:
            initial.setPlainText(self._startup_example_source)
        initial.setParent(self)
        self.highlighter = FaujaHighlighter(initial)
        self.highlighter.setParent(self)
        self._add_document(initial.toPlainText(), document=initial)
        self._startup_document = self.documents[0] if is_startup_example else None
        self.tabs.currentChanged.connect(self._activate)
        self.files.currentRowChanged.connect(self._select_from_explorer)
        window.nodes["new_file"].clicked.connect(self.new_file)
        window.nodes["open_file"].clicked.connect(self.open_dialog)
        window.nodes["save_file"].clicked.connect(self.save)
        self.builder_button = window.nodes["create_script"]
        self.builder_button.clicked.connect(self.open_builder)
        self._activate(0)
        self.panes = IdePanes(window)
        self._apply_layout_defaults()
        window.nodes["debug_frame"].installEventFilter(self)
        self.result_side_by_side = False
        self.result_options = QToolButton(window.nodes["debug_frame"])
        self.result_options.setText("⚙")
        self.result_options.setToolTip("Disposition de l’aperçu")
        self.result_options.setAccessibleName("Options de disposition de l’aperçu")
        self.result_options.setPopupMode(QToolButton.ToolButtonPopupMode.InstantPopup)
        self.result_options.setStyleSheet(
            "QToolButton { background:#123f57; color:#00e5ff; border:1px solid #267196;"
            " border-radius:8px; font-size:22px; }"
            "QToolButton:hover { background:#1b5770; }")
        result_menu = QMenu(self.result_options)
        self.detach_action = result_menu.addAction("Détacher l’aperçu", self.detach_result)
        self.side_by_side_action = result_menu.addAction("Afficher côte à côte avec l’éditeur")
        self.side_by_side_action.setCheckable(True)
        self.side_by_side_action.toggled.connect(self.set_result_side_by_side)
        self.result_options.setMenu(result_menu)
        self._position_result_button()
        self.result_options.show()
        library = self.panes.sidebar_catalog
        library.saved_scripts.itemDoubleClicked.connect(lambda _: self.load_selected_script())
        library.saved_filter.textChanged.connect(self._filter_saved_scripts)
        library.saved_previous.clicked.connect(lambda: self._change_saved_scripts_page(-1))
        library.saved_next.clicked.connect(lambda: self._change_saved_scripts_page(1))
        self._saved_script_page = 0
        self._saved_script_watcher = QFileSystemWatcher(self)
        self._saved_script_refresh = QTimer(self)
        self._saved_script_refresh.setSingleShot(True)
        self._saved_script_refresh.setInterval(125)
        self._saved_script_refresh.timeout.connect(self.refresh_saved_scripts)
        self._saved_script_retry = QTimer(library.saved_scripts)
        self._saved_script_retry.setSingleShot(True)
        self._saved_script_retry.setInterval(1000)
        self._saved_script_retry.timeout.connect(self._retry_saved_script_watch)
        self._saved_script_watcher.directoryChanged.connect(lambda _: self._saved_script_refresh.start())
        self.refresh_saved_scripts()
        self.expose_button = QToolButton(self.tabs)
        self.expose_button.setText("Exposer le champ")
        self.expose_button.setToolTip("Exposer ou masquer le champ sous le curseur")
        self.expose_button.setAccessibleName("Exposer le champ sélectionné")
        self.expose_button.clicked.connect(
            lambda: self.toggle_field_exposure(self.editor.textCursor().blockNumber() + 1))
        self.import_button = QToolButton(self.tabs)
        self.import_button.setText("Importer un script")
        self.import_button.setToolTip("Afficher un script et éditer ses champs exposés")
        self.import_button.setAccessibleName("Importer un script")
        self.tab_actions = QToolButton(self.tabs)
        self.tab_actions.setText("Scripts")
        self.tab_actions.setToolTip("Importer un script ou gérer ses champs exposés")
        self.tab_actions.setAccessibleName("Autres actions sur les scripts")
        self.actions_menu = QMenu(self.tab_actions)
        self.command_surfaces = None
        for title, sequence, mode in (("Palette de commandes…", "Ctrl+K", "palette"),
                                      ("Console de commandes…", "Ctrl+Shift+K", "console")):
            action = self.actions_menu.addAction(title, lambda checked=False, selected=mode: self.open_command_surface(selected))
            action.setShortcut(QKeySequence(sequence))
            self.window.addAction(action)
        self.actions_menu.addSeparator()
        self.actions_menu.addAction("Plan avant exécution…", self.open_execution_plan)
        self.actions_menu.addAction("Importer un script", self.import_dialog)
        self.actions_menu.addAction("Ouvrir un exemple…", self.open_example_dialog)
        self.actions_menu.addAction("Insérer un snippet…", self.insert_snippet_dialog)
        self.save_recipe_action = self.actions_menu.addAction(
            "Enregistrer la sélection comme recette…", self.save_recipe_dialog)
        self.save_recipe_action.setEnabled(self.editor.textCursor().hasSelection())
        self.editor.copyAvailable.connect(self.save_recipe_action.setEnabled)
        self.actions_menu.addAction("Modifier un fichier en direct…", self.open_live_file_dialog)
        self.expose_action = self.actions_menu.addAction(
            "Exposer le champ sous le curseur",
            lambda: self.toggle_field_exposure(self.editor.textCursor().blockNumber() + 1))
        self.tab_actions.setMenu(self.actions_menu)
        self.tab_actions.setPopupMode(QToolButton.ToolButtonPopupMode.InstantPopup)
        self.tab_actions.setStyleSheet(
            "QToolButton { color:#d7ffff; background:#123047; border:1px solid #267196;"
            " border-radius:5px; padding:3px 7px; font-size:12px; }"
            "QToolButton:hover { border-color:#70f5ff; background:#19435b; }")
        self.cancel_button = QToolButton(self.tabs)
        self.cancel_button.setText("Arrêter")
        self.cancel_button.setToolTip("Demander l'arrêt du script en cours")
        self.cancel_button.setAccessibleName("Arrêter l'exécution du script")
        self.cancel_button.setStyleSheet(
            "QToolButton { color:#fff2e8; background:#573021; border:1px solid #ed8b57;"
            " border-radius:5px; padding:3px 7px; font-size:12px; }"
            "QToolButton:hover { background:#78402b; }")
        self.cancel_button.clicked.connect(self.cancel_execution)
        self.cancel_button.hide()
        self.tabs.installEventFilter(self)
        self.tabs.setCornerWidget(self.tab_actions, Qt.Corner.TopRightCorner)
        self._position_tab_actions()
        self._update_expose_button()
        self.hover = IdeHover(window, self.tabs, self.files)
        self.completion = ScriptCompletion(self.editor, self.catalog, self.language,
                                           directory_base=lambda: self.path.parent if self.path else self.scripts_dir)
        self.path_picker = ScriptPathPicker(self)
        self.configuration_button = create_widget("icon_button_outline", {
            "text": "Configuration", "symbol": "settings",
            "accessible_name": "Ouvrir le menu de configuration",
        }, window.surface)
        self.configuration_button.setGeometry(744, 17, 150, 48)
        configuration_menu = QMenu(self.configuration_button)
        from fhud.ui.motion_settings import application_motion_policy
        self.motion_policy = application_motion_policy()
        from .status_motion import StatusMotion
        self.status_motion = StatusMotion(self.window.nodes["status"], self.motion_policy)
        self.motion_action = configuration_menu.addAction("Animations de l’interface")
        self.motion_action.setCheckable(True)
        self.motion_action.setChecked(self.motion_policy.effective)
        self.motion_action.toggled.connect(self._set_motion_enabled)
        self.motion_policy.changed.connect(self._sync_motion_action)
        self.language_action = configuration_menu.addAction(self.texts.setup("language.title") + "…",
                                                            self.open_language_dialog)
        self.extension_action = configuration_menu.addAction(self.texts.setup("module.extensions"),
                                                             self.open_modules)
        configuration_menu.addAction("Créer ou modifier un mot-clé Python…",
                                     lambda: self.open_builtin_editor())
        configuration_menu.addAction("Environnement…", self.open_environment_dialog)
        configuration_menu.addAction("Affichage de l’IDE…", self.open_preferences_dialog)
        configuration_menu.addAction("Raccourci Windows…", self.open_activation_dialog)
        if community is None:
            configuration_menu.addAction("Reconnecter le médiateur SoftHUB", self.reconnect_widget_mediator)
        configuration_menu.addAction("Identifiants et secrets…", self.open_credentials_dialog)
        self.configuration_button.setMenu(configuration_menu)
        self.configuration_button.show()
        from .editor_locale import EditorLocale
        self.locale = EditorLocale(self)
        self.locale.apply(first=True)
        if self._language_needs_selection:
            QTimer.singleShot(0, lambda: self._language_needs_selection and self.open_language_dialog())

    def _with_modules(self, catalog):
        if self.community or self.module_store.root.is_dir():
            return self.module_store.catalog(base=catalog, managed=bool(self.community))
        return catalog

    def open_modules(self):
        if self.community:
            return self.community.manage()
        from FaujaLang.personal_builtins import load_catalog
        from .module_dialog import manage_modules
        manage_modules(self.window, self.module_store, self.language)
        catalog, error = load_catalog(self.builtin_profile)
        self.catalog = self._with_modules(catalog)
        self.completion.catalog = self.catalog
        self.completion.refresh()
        sidebar = self.panes.sidebar_catalog
        sidebar.catalog = self.catalog
        sidebar.refresh_builtins()
        sidebar.refresh_search()
        sidebar.show_focused_keyword()
        if self.command_surfaces is not None:
            self.command_surfaces.workspace.refresh_modules()
            self.command_surfaces.refresh_builtins()
        if error or self.module_store.errors:
            self.window.nodes["status"].setText(error or " · ".join(self.module_store.errors.values()))

    def open_language_dialog(self):
        if hasattr(self, "language_dialog") and self.language_dialog.isVisible():
            return self.language_dialog
        from .language_dialog import language_dialog
        self.language_dialog = language_dialog(self)
        self.language_dialog.open()
        return self.language_dialog

    def change_languages(self, selected, interface="", *, reload_files=False):
        if selected != self.language:
            interface = ""
        save_language(self.language_path, selected, interface=interface)
        self.language = selected
        self._language_needs_selection = False
        if reload_files:
            self.texts.reload()
        self.texts.select(selected, interface)
        if self.community:
            self.community.set_language(selected)
        record = self._startup_document
        if (record is not None and record.path is None and not record.dirty
                and record.document.toPlainText() == self._startup_example_source):
            self._startup_example_source = STARTUP_EXAMPLES[selected]
            record.document.setPlainText(self._startup_example_source)
            record.saved_source = self._startup_example_source
            record.document.setModified(False)
        self.completion.language = selected
        self.completion.refresh()
        self.locale.apply()

    def open_preferences_dialog(self):
        from .preferences_dialog import PreferencesDialog
        PreferencesDialog(self).exec()

    def open_activation_dialog(self):
        from .activation_dialog import activation_dialog
        dialog = activation_dialog(self)
        dialog.exec()
        return dialog

    def reconnect_widget_mediator(self):
        mediator = getattr(self, "widget_mediator", None)
        if mediator is not None:
            mediator.reconnect()
        else:
            self.window.nodes["status"].setText(self.texts("Médiateur disponible depuis le lancement normal de FAUJA"))

    def _apply_layout_defaults(self):
        left = self.preferences.sidebar_width
        width = self.panes.horizontal.width() - self.panes.horizontal.handleWidth()
        self.panes.horizontal.setSizes([left, max(200, width - left)])
        height = self.panes.vertical.height() - self.panes.vertical.handleWidth()
        debugger = min(self.preferences.debugger_height, max(180, height - 200))
        self.panes.vertical.setSizes([max(200, height - debugger), debugger])

    def apply_preferences(self, preferences: IdePreferences):
        self.preferences = preferences
        self.preferences_error = ""
        self._apply_layout_defaults()
        for record in self.documents:
            if record.result_view is not None:
                record.result_view.mosaic.apply_preferences(preferences)
        if self.active.result_content is not None:
            host = self.panes.preview_host if self.result_side_by_side else self.panes.debug_preview_host
            host.hide()
            self._refresh_side_details(self.active)

    def open_environment_dialog(self):
        from .environment_dialog import EnvironmentDialog
        try:
            self.environment_config = load_environment(self.environment_path)
            self.environment_error = ""
        except (OSError, ValueError, KeyError, TypeError) as error:
            self.environment_error = self.texts('Configuration IDE illisible : {}', error)
        dialog = EnvironmentDialog(self)
        dialog.exec()
        return dialog

    def open_credentials_dialog(self):
        from .credentials_dialog import CredentialsDialog
        dialog = CredentialsDialog(self)
        dialog.exec()
        return dialog

    def open_live_file_dialog(self):
        from .live_file_dialog import LiveFileDialog

        dialog = LiveFileDialog(self.window)
        dialog.exec()
        return dialog

    def open_builtin_editor(self, parent=None):
        import sqlite3

        from .builtin_dialog import BuiltinEditor

        try:
            editor = BuiltinEditor(self, parent or self.window)
        except (ValueError, OSError, sqlite3.Error) as error:
            self.window.nodes["status"].setText(self.texts('Profil des mots-clés indisponible : {}', error))
            return
        if editor.dialog.exec():
            from FaujaLang.personal_builtins import load_catalog

            catalog, error = load_catalog(self.builtin_profile)
            if error:
                self.window.nodes["status"].setText(error)
                editor.dialog.deleteLater()
                return
            self.catalog = self._with_modules(catalog)
            self.completion.catalog = self.catalog
            sidebar = self.panes.sidebar_catalog
            sidebar.catalog = self.catalog
            sidebar.refresh_builtins()
            sidebar.refresh_search()
            sidebar.show_focused_keyword()
            if self.command_surfaces is not None:
                self.command_surfaces.refresh_builtins()
            self.window.nodes["status"].setText(self.texts("Mot-clé Python enregistré."))
        editor.dialog.deleteLater()

    def _prepare_voice(self):
        if self.community is None and self.editor.hasFocus() and self.editor.document().isModified():
            self.voice_warmup.observe(self.editor.textCursor().block().text())

    def open_command_surface(self, mode='palette'):
        if self.community:
            return self.community.open_console(mode)
        from fauja.command_workspace import CommandWorkspace
        from .command_console import CommandSurfaces
        if self.command_surfaces is None or self.command_surfaces.closed:
            def directory():
                if self.active.path is not None:
                    return self.active.path.parent
                return self.scripts_dir if self.scripts_dir.is_dir() else Path.home()
            self.command_surfaces = CommandSurfaces(self.window, base_dir=directory,
                                                    language=lambda: self.language,
                                                    workspace=CommandWorkspace(script_catalog=lambda: self.catalog),
                                                    builtin_profile=self.builtin_profile,
                                                    open_builtin_editor=self.open_builtin_editor)
        return self.command_surfaces.open(mode)

    def _shutdown_command_surfaces(self):
        if getattr(self, 'command_surfaces', None) is not None:
            self.command_surfaces.shutdown()
        self.voice_warmup.close()

    def apply_environment(self, config: IdeEnvironment):
        self.environment_config = config
        self.environment_error = ""
        if self._scripts_dir_override is None:
            self.scripts_dir = config.root("user_scripts")
            self.panes.sidebar_catalog.values_path = self.scripts_dir / "values.json"
            self.panes.sidebar_catalog.refresh_values()
            self.refresh_saved_scripts()
        self.window.nodes["status"].setText(self.texts("Configuration de l'environnement enregistrée"))

    def open_example_dialog(self):
        directory = self.environment_config.root("examples")
        selected = choose_file(self.window, self.texts("Ouvrir un exemple FAUJA"), directory, "open")
        return self.open_file(selected) if selected else False

    def insert_snippet_dialog(self):
        directory = self.environment_config.root("snippets")
        selected = choose_file(self.window, self.texts("Insérer un snippet FAUJA"), directory, "open")
        if selected is None:
            return False
        try:
            source = selected.read_text(encoding="utf-8-sig")
        except (OSError, UnicodeError) as error:
            self.window.nodes["status"].setText(self.texts('Snippet illisible : {}', error))
            return False
        return self.insert_saved_value(source)

    def save_recipe_dialog(self):
        """Sauvegarde un fragment explicite, sans modifier le document ni l'exécuter.

        Une recette est un snippet : ses variables et chemins relatifs seront
        résolus dans le script où l'auteur choisira ensuite de l'insérer.
        """
        cursor = self.editor.textCursor()
        if not cursor.hasSelection():
            self.window.nodes["status"].setText(self.texts("Sélectionnez le code à réutiliser"))
            return False
        source = cursor.selectedText().replace("\u2029", "\n")
        if not source.strip():
            self.window.nodes["status"].setText(self.texts("La sélection ne contient pas de code"))
            return False
        directory = self.environment_config.root("snippets")
        selected = choose_file(self.window, self.texts("Enregistrer la sélection comme recette"), directory,
                               "save", proposed_name="recette.fja")
        if selected is None:
            return False
        selected = Path(selected).resolve()
        if selected.suffix.casefold() != ".fja":
            self.window.nodes["status"].setText(self.texts("Une recette doit utiliser l'extension .fja"))
            return False
        if any(record.path is not None and record.path.resolve() == selected
               for record in self.documents):
            self.window.nodes["status"].setText(self.texts("Choisissez un fichier distinct des scripts ouverts"))
            return False
        try:
            write_atomic_text(selected, source)
        except (OSError, UnicodeError) as error:
            self.window.nodes["status"].setText(self.texts('Recette non enregistrée : {}', error))
            return False
        self.window.nodes["status"].setText(
            self.texts('Recette enregistrée : {} — à insérer ; variables et chemins dans le script cible', selected.name))
        return True

    @property
    def active(self) -> ScriptDocument:
        return self.documents[self.current_index]

    @property
    def path(self) -> Path | None:
        return self.active.path

    @property
    def dirty(self) -> bool:
        return self.active.dirty

    def eventFilter(self, watched, event):
        if watched is self.window and event.type() == QEvent.Type.Show and self._layout_defaults_pending:
            self._layout_defaults_pending = False
            QTimer.singleShot(0, self._apply_layout_defaults)
        if watched is self.window.nodes["debug_frame"] and event.type() == QEvent.Type.Resize:
            self._position_result_view()
            self._position_result_button()
        if watched is self.tabs and event.type() == QEvent.Type.Resize:
            self._position_tab_actions()
        if watched is self.window and event.type() == QEvent.Type.Close:
            if self.close_pending:
                if self.execution_job is not None:
                    event.ignore()
                    return True
                self._shutdown_command_surfaces()
                return super().eventFilter(watched, event)
            if not self._confirm_all_changes():
                event.ignore()
                return True
            if self.execution_job is not None:
                self.close_pending = True
                self.cancel_execution()
                self.window.nodes["status"].setText(self.texts("Fermeture après l'arrêt du script"))
                self.window.setEnabled(False)
                self.close_timer.start()
                event.ignore()
                return True
            self._shutdown_command_surfaces()
        if (watched is self.editor or watched is self.editor_viewport) and event.type() == QEvent.Type.Wheel:
            if event.modifiers() & Qt.KeyboardModifier.ControlModifier:
                self._zoom_wheel_delta += event.angleDelta().y() or event.pixelDelta().y() * 3
                steps = int(self._zoom_wheel_delta / 120)
                if steps:
                    self._zoom_wheel_delta -= steps * 120
                    self._editor_font_points = max(8, min(28, self._editor_font_points + steps))
                    self._apply_editor_font()
                event.accept()
                return True
            self._zoom_wheel_delta = 0
        if (watched is self.editor_viewport and event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton and hasattr(self, "panes")):
            cursor = self.editor.cursorForPosition(event.position().toPoint())
            self.panes.sidebar_catalog.show_clicked_keyword(cursor.blockNumber())
        if watched is self.editor_viewport and event.type() == QEvent.Type.MouseMove:
            cursor = self.editor.cursorForPosition(event.position().toPoint())
            shape = (Qt.CursorShape.IBeamCursor if self._editable_import_position(cursor)
                     else Qt.CursorShape.ArrowCursor)
            if self.editor_viewport.cursor().shape() != shape:
                self.editor_viewport.setCursor(shape)
        if watched is self.editor_viewport and event.type() == QEvent.Type.Leave:
            self.editor_viewport.setCursor(Qt.CursorShape.IBeamCursor)
        if watched is self.editor and event.type() == QEvent.Type.KeyPress:
            if self._blocks_import_edit(event):
                self.window.nodes["status"].setText(self.texts("Import : seuls les champs exposés sont modifiables"))
                return True
            if self._edit_tree_line(event):
                return True
            if event.key() in (Qt.Key.Key_Return, Qt.Key.Key_Enter) and event.modifiers() == Qt.KeyboardModifier.NoModifier:
                cursor = self.editor.textCursor()
                current = cursor.block().text()
                prefix = current[:len(current) - len(current.lstrip(" \t"))]
                if opens_context(current):
                    prefix += "    " if prefix and "\t" not in prefix else "\t"
                cursor.insertText("\n" + prefix)
                return True
        return super().eventFilter(watched, event)

    def _position_tab_actions(self):
        """Keep the visible script actions in the tab strip without Qt hiding them."""
        actions = getattr(self, "tab_actions", None)
        if actions is None or self.tabs.width() <= 0:
            return
        actions.adjustSize()
        width = min(actions.sizeHint().width(), self.tabs.width())
        actions.setGeometry(max(0, self.tabs.width() - width - 4), 2, width, 34)
        actions.raise_()
        actions.show()
        cancel = getattr(self, "cancel_button", None)
        if cancel is not None and self.execution_job is not None:
            cancel.adjustSize()
            cancel_width = cancel.sizeHint().width()
            cancel.setGeometry(max(0, actions.x() - cancel_width - 4), 2,
                               cancel_width, 34)
            cancel.raise_()
            cancel.show()

    def cancel_execution(self) -> bool:
        job = self.execution_job
        if job is None:
            return False
        job.cancel_event.set()
        self.present_chatgpt_preview(None, job.record)
        self.cancel_button.setEnabled(False)
        self.window.nodes["status"].setText(self.texts("Arrêt demandé · attente de la fin de l'action en cours"))
        return True

    def _close_wait_expired(self) -> None:
        if not self.close_pending or self.execution_job is None:
            return
        self.close_pending = False
        self.window.setEnabled(True)
        self.window.nodes["status"].setText(
            self.texts("Action encore en cours après 10 s · fenêtre réactivée"))

    def _import_kind(self, block_number: int) -> str | None:
        inside = False
        block = self.editor.document().firstBlock()
        while block.isValid() and block.blockNumber() <= block_number:
            line = block.text()
            if line.startswith(START):
                inside = True
            if block.blockNumber() == block_number:
                if not inside:
                    return None
                if line.startswith(TREE):
                    return "tree"
                if line.startswith(PUBLIC):
                    return "public"
                return "private"
            if line == END:
                inside = False
            block = block.next()
        return None

    def _public_value_span(self, block) -> tuple[int, int] | None:
        if self._import_kind(block.blockNumber()) != "public":
            return None
        colon = block.text().find(":", len(PUBLIC))
        if colon < 0:
            return None
        return block.position() + colon + 1, block.position() + len(block.text())

    def _tree_span(self, block) -> tuple[int, int]:
        return block.position() + len(TREE), block.position() + len(block.text())

    def _editable_import_position(self, cursor: QTextCursor) -> bool:
        block = cursor.block()
        kind = self._import_kind(block.blockNumber())
        if kind is None:
            return True
        if kind == "public":
            span = self._public_value_span(block)
        elif kind == "tree":
            span = self._tree_span(block)
        else:
            return False
        return span is not None and span[0] <= cursor.position() <= span[1]

    def _edit_tree_line(self, event) -> bool:
        cursor = self.editor.textCursor()
        if self._import_kind(cursor.blockNumber()) != "tree":
            return False
        line = cursor.block().text()[len(TREE):]
        indent = line[:len(line) - len(line.lstrip(" \t"))]
        if event.key() in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
            if cursor.hasSelection():
                return False
            if opens_context(line):
                indent += "    " if indent and "\t" not in indent else "\t"
            cursor.insertText("\n" + TREE + indent)
            return True
        if (event.key() == Qt.Key.Key_V
                and event.modifiers() & Qt.KeyboardModifier.ControlModifier):
            pasted = QApplication.clipboard().text()
            if "\n" in pasted:
                cursor.insertText(pasted.replace("\n", "\n" + TREE + indent))
                return True
        return False

    def _blocks_import_edit(self, event) -> bool:
        key = event.key()
        ctrl = bool(event.modifiers() & Qt.KeyboardModifier.ControlModifier)
        mutates = bool(event.text() and not ctrl) or key in (Qt.Key.Key_Backspace, Qt.Key.Key_Delete,
                                                               Qt.Key.Key_Return, Qt.Key.Key_Enter)
        mutates = mutates or (ctrl and key in (Qt.Key.Key_V, Qt.Key.Key_X))
        if not mutates:
            return False
        cursor = self.editor.textCursor()
        first, last = cursor.selectionStart(), cursor.selectionEnd()
        first_block = self.editor.document().findBlock(first)
        last_block = self.editor.document().findBlock(last)
        if first_block != last_block:
            if all(self._import_kind(number) == "tree" for number in range(
                    first_block.blockNumber(), last_block.blockNumber() + 1)):
                return (first < self._tree_span(first_block)[0]
                        or last < self._tree_span(last_block)[0])
            return any(self._import_kind(number) is not None for number in range(
                first_block.blockNumber(), last_block.blockNumber() + 1))
        kind = self._import_kind(first_block.blockNumber())
        if kind is None:
            return False
        if kind == "tree":
            start, end = self._tree_span(first_block)
            if not start <= first <= last <= end:
                return True
            return (not cursor.hasSelection() and
                    ((key == Qt.Key.Key_Backspace and first == start)
                     or (key == Qt.Key.Key_Delete and first == end)))
        span = self._public_value_span(first_block)
        if span is None or key in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
            return True
        if not span[0] <= first <= last <= span[1]:
            return True
        if not cursor.hasSelection() and ((key == Qt.Key.Key_Backspace and first == span[0])
                                          or (key == Qt.Key.Key_Delete and first == span[1])):
            return True
        if ctrl and key in (Qt.Key.Key_Backspace, Qt.Key.Key_Delete):
            return True
        if ctrl and key == Qt.Key.Key_X and not cursor.hasSelection():
            return True
        return ctrl and key == Qt.Key.Key_V and "\n" in QApplication.clipboard().text()

    def _import_bounds(self, block_number: int):
        if self._import_kind(block_number) is None:
            return None
        document = self.editor.document()
        start = document.findBlockByNumber(block_number)
        while start.isValid() and not start.text().startswith(START):
            start = start.previous()
        end = document.findBlockByNumber(block_number)
        while end.isValid() and end.text() != END:
            end = end.next()
        return (start, end) if start.isValid() and end.isValid() else None

    def _select_import(self, block_number: int):
        bounds = self._import_bounds(block_number)
        if bounds is None:
            return None
        start, end = bounds
        cursor = QTextCursor(self.editor.document())
        cursor.setPosition(start.position())
        cursor.setPosition(end.next().position() if end.next().isValid()
                           else end.position() + len(end.text()), QTextCursor.MoveMode.KeepAnchor)
        return cursor

    def remove_import(self, block_number: int) -> bool:
        cursor = self._select_import(block_number)
        if cursor is None:
            return False
        cursor.removeSelectedText()
        self.window.nodes["status"].setText(self.texts("Import supprimé"))
        return True

    def refresh_import(self, block_number: int) -> bool:
        bounds = self._import_bounds(block_number)
        if bounds is None:
            return False
        start, end = bounds
        lines = []
        block = start
        while block.isValid():
            lines.append(block.text())
            if block == end:
                break
            block = block.next()
        try:
            updated = refresh_import_block("\n".join(lines) + "\n",
                                           self.active.path.parent if self.active.path else Path.cwd())
        except ScriptImportError as error:
            self.window.nodes["status"].setText(str(error))
            return False
        cursor = self._select_import(block_number)
        cursor.insertText(updated)
        self.window.nodes["status"].setText(self.texts("Import actualisé"))
        return True

    def _editor_menu(self, position):
        menu = self._build_editor_menu(position)
        menu.exec(self.editor_viewport.mapToGlobal(position))
        menu.deleteLater()

    def _build_editor_menu(self, position):
        cursor = self.editor.cursorForPosition(position)
        block = cursor.block()
        value = value_at_code_position(block.text(), cursor.positionInBlock())
        menu = self.editor.createStandardContextMenu() if self._import_kind(block.blockNumber()) is None else None
        if menu is None:
            from PySide6.QtWidgets import QMenu
            menu = QMenu(self.editor)
            copy = menu.addAction(self.texts("Copier"))
            copy.triggered.connect(self.editor.copy)
            menu.addSeparator()
            menu.addAction(self.texts("Actualiser l'import"), lambda: self.refresh_import(block.blockNumber()))
            menu.addAction(self.texts("Supprimer l'import"), lambda: self.remove_import(block.blockNumber()))
        else:
            menu.addSeparator()
            if block.text().lstrip().startswith(".") and ":" in block.text():
                marked = block.previous().text().strip() == "# @EXPOSE"
                action = menu.addAction(self.texts("Ne plus exposer ce champ") if marked else self.texts("Exposer ce champ"))
                action.triggered.connect(lambda: self.toggle_field_exposure(block.blockNumber() + 1))
            menu.addAction(self.texts("Importer un script…"), self.import_dialog)
        if value is not None:
            menu.addSeparator()
            menu.addAction(self.texts("Enregistrer comme variable"), lambda: self.panes.sidebar_catalog.prefill_value(*value))
        return menu

    def toggle_field_exposure(self, line_number: int) -> bool:
        before = self.editor.document().findBlockByNumber(line_number - 1)
        was_marked = before.previous().text().strip() == "# @EXPOSE"
        cursor_column = self.editor.textCursor().positionInBlock()
        try:
            source = toggle_exposure(self.editor.toPlainText(), line_number)
        except ScriptImportError as error:
            self.window.nodes["status"].setText(str(error))
            return False
        cursor = self.editor.textCursor()
        cursor.select(QTextCursor.SelectionType.Document)
        cursor.insertText(source)
        updated_line = line_number - 1 if was_marked else line_number + 1
        target = self.editor.document().findBlockByNumber(updated_line - 1)
        if target.isValid():
            cursor.setPosition(target.position() + min(cursor_column, len(target.text())))
            self.editor.setTextCursor(cursor)
        self.window.nodes["status"].setText(self.texts("Exposition du champ modifiée"))
        self._update_expose_button()
        return True

    def import_dialog(self):
        path = choose_file(self.window, self.texts("Importer un script FAUJA"),
                           self.active.path.parent if self.active.path else self.scripts_dir,
                           "open")
        return self.import_file(path) if path else False

    def import_file(self, path: Path) -> bool:
        if self.active.path is not None and path.resolve() == self.active.path.resolve():
            self.window.nodes["status"].setText(self.texts("Un script ne peut pas s'importer lui-même"))
            return False
        try:
            block = import_block(path, self.active.path.parent if self.active.path else None)
        except ScriptImportError as error:
            self.window.nodes["status"].setText(str(error))
            return False
        cursor = self.editor.textCursor()
        cursor.movePosition(QTextCursor.MoveOperation.End)
        prefix = "\n" if self.editor.toPlainText() and not self.editor.toPlainText().endswith("\n") else ""
        cursor.insertText(prefix + block)
        self.window.nodes["status"].setText(self.texts('Script importé · {}', path.name))
        return True

    def _apply_editor_font(self):
        self.editor.setStyleSheet(
            "QPlainTextEdit { background:#07182b; color:#e1f5ff; border:0; padding:5px;"
            f"font-family:'Consolas'; font-size:{self._editor_font_points}pt; }}"
        )
        self.editor.setTabStopDistance(QFontMetricsF(self.editor.font()).horizontalAdvance("    "))
        for record in self.documents:
            record.document.setDefaultFont(self.editor.font())

    def _add_document(self, source: str, *, path: Path | None = None,
                      document: QTextDocument | None = None) -> int:
        if document is None:
            document = QTextDocument(self)
            document.setDocumentLayout(QPlainTextDocumentLayout(document))
            document.setDefaultFont(self.editor.font())
            document.setPlainText(source)
        if path is None:
            self.untitled_count += 1
            name = self.texts("Sans titre.fja") if self.untitled_count == 1 else self.texts('Sans titre {}.fja', self.untitled_count)
        else:
            name = path.name
        record = ScriptDocument(document, name, source, path,
                                untitled_number=0 if path else self.untitled_count,
                                output=self.texts("Le résultat de l'exécution apparaîtra ici."),
                                diagnostics=self.texts("Aucun diagnostic"))
        document.contentsChanged.connect(lambda record=record: self._document_changed(record))
        document.contentsChange.connect(lambda position, removed, added, record=record:
                                        self._keyword_inserted(record, position, added))
        self.documents.append(record)
        with QSignalBlocker(self.tabs):
            page = QWidget()
            index = self.tabs.addTab(page, record.label)
            add_close_button(self.tabs, index, page, self.close_tab)
            self.tabs.setCurrentIndex(index)
        self._activate(index)
        return index

    def _sync_motion_action(self, enabled):
        if isValid(self.motion_action):
            with QSignalBlocker(self.motion_action):
                self.motion_action.setChecked(enabled)

    def _set_motion_enabled(self, enabled):
        from fhud.ui.motion_settings import set_application_motion_enabled
        try:
            set_application_motion_enabled(enabled)
            self._sync_motion_action(self.motion_policy.effective)
        except (OSError, ValueError, RuntimeError) as error:
            self._sync_motion_action(self.motion_policy.effective)
            self.window.nodes["status"].setText(self.texts('Réglage des animations indisponible : {}', error))

    def open_execution_plan(self):
        """Consulte un instantané du script sans remplacer son résultat."""
        from FaujaLang.execution_plan import plan_script, format_plan
        from FaujaLang.script_files import ScriptFileError
        from fhud.ui import apply_theme

        record = self.active
        path = record.path or self.scripts_dir / record.name
        try:
            content = format_plan(plan_script(path, self.catalog,
                                              source_override=record.document.toPlainText()))
        except ScriptFileError as error:
            content = self.texts('Plan indisponible : {}', error)
        dialog = create_widget("dialog_separated", {
            "title": self.texts('Plan · {}', record.name),
            "message": self.texts("Consultation sans exécution · instantané du script actuel"),
            "details": "",
            "buttons": [{"id": "close", "text": self.texts("Fermer"), "role": "reject"}],
        }, self.window)
        dialog.setWindowTitle(self.texts('Plan avant exécution · {}', record.name))
        dialog.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose)
        view = create_widget("text_edit", {"text": content, "read_only": True}, dialog)
        view.setObjectName("execution_plan")
        view.setAccessibleName(self.texts("Plan avant exécution"))
        dialog.body.insertWidget(max(0, dialog.body.count() - 1), view)
        dialog.resize(850, 600)
        apply_theme(dialog, self.window.fhud_theme)
        dialog.open()
        return dialog

    def _activate(self, index: int):
        if not 0 <= index < len(self.documents):
            return
        if hasattr(self, "completion"):
            self.completion.invalidate()
        if 0 <= self.current_index < len(self.documents):
            current = self.documents[self.current_index]
            if current.result_view is not None:
                current.result_view.hide()
                if hasattr(self, "panes") and current.result_view.mosaic.details.parent() in (self.panes.preview_host, self.panes.debug_preview_host):
                    current.result_view.mosaic.set_details_host(None)
            if current.result_dialog is not None:
                current.result_dialog.hide()
            if self.editor.document() is current.document:
                current.cursor_position = self.editor.textCursor().position()
        self.current_index = index
        record = self.active
        if self.editor.document() is not record.document:
            self.editor.setDocument(record.document)
            self.highlighter.setDocument(record.document)
            self.highlighter.rehighlight()
            self.editor.setTabStopDistance(
                QFontMetricsF(self.editor.font()).horizontalAdvance("    "))
            cursor = QTextCursor(record.document)
            cursor.setPosition(min(record.cursor_position, max(0, record.document.characterCount() - 1)))
            self.editor.setTextCursor(cursor)
        with QSignalBlocker(self.tabs):
            self.tabs.setCurrentIndex(index)
        self._refresh_labels()
        self._refresh_import_tint()
        self.editor_outline.update()
        self.window.nodes["output"].setPlainText(
            record.chatgpt_preview if record.chatgpt_preview is not None else record.output)
        self._show_record_result(record)
        self.window.nodes["diagnostics"].setText(record.diagnostics)
        self._update_position()
        if hasattr(self, "completion"):
            self.completion.panel.hide()

    def _keyword_inserted(self, record, position, added):
        # Le document de session peut encore émettre contentsChange après la
        # destruction du widget natif, même si son objet Python existe encore.
        if added <= 0 or not isValid(self.editor) or not hasattr(self, "panes"):
            return
        if self.editor.document() is record.document:
            self.panes.sidebar_catalog.note_inserted_keyword(position, added)

    def _document_changed(self, record: ScriptDocument):
        if record in self.documents and isValid(self.files):
            self._refresh_labels()
            if record is self.active:
                self.window.nodes["status"].setText(self.texts("Modifié · analyser ou exécuter pour vérifier"))
                self._refresh_import_tint()

    def _refresh_import_tint(self):
        selections = []
        inside = False
        block = self.editor.document().firstBlock()
        while block.isValid():
            line = block.text()
            if line.startswith(START):
                inside = True
            if inside:
                selection = QTextEdit.ExtraSelection()
                selection.cursor = QTextCursor(block)
                selection.format.setBackground(QColor("#143a4e" if line.startswith((PUBLIC, TREE))
                                                      else "#10283a"))
                selection.format.setProperty(QTextFormat.Property.FullWidthSelection, True)
                selections.append(selection)
            if line == END:
                inside = False
            block = block.next()
        self.editor.setExtraSelections(selections)

    def _refresh_labels(self):
        with QSignalBlocker(self.files):
            self.files.clear()
            for index, record in enumerate(self.documents):
                self.tabs.setTabText(index, record.label)
                self.tabs.setTabToolTip(index, str(record.path) if record.path else record.name)
                item = QListWidgetItem(record.label)
                item.setToolTip(str(record.path) if record.path else record.name)
                self.files.addItem(item)
                attach_action_row(self.files, item, record.label, [
                    ("save", self.texts('Enregistrer {}', record.name), "save",
                     lambda record=record: self._file_row_action(record, "save")),
                    ("run", self.texts('Exécuter {}', record.name), "play",
                     lambda record=record: self._file_row_action(record, "run")),
                ])
            self.files.setCurrentRow(self.current_index)
        if self.documents and self.current_index >= 0:
            record = self.active
            self.window.setWindowTitle(
                f"{record.name}{' *' if record.dirty else ''} · FAUJA IDE {FAUJA_VERSION}")

    def _select_from_explorer(self, index: int):
        if 0 <= index < len(self.documents):
            self.tabs.setCurrentIndex(index)

    def _file_row_action(self, record: ScriptDocument, action: str):
        if record not in self.documents:
            return False
        self.tabs.setCurrentIndex(self.documents.index(record))
        if action == "save":
            return self.save()
        if action == "run":
            self.window.nodes["execute"].click()
            return True
        return False

    def _update_position(self):
        cursor = self.editor.textCursor()
        self.window.nodes["position"].setText(f"L{cursor.blockNumber() + 1} : C{cursor.positionInBlock() + 1}")
        if hasattr(self, "panes"):
            self.panes.position_footer()
        if hasattr(self, "expose_button"):
            self._update_expose_button()

    def _update_expose_button(self):
        block = self.editor.textCursor().block()
        eligible = (self._import_kind(block.blockNumber()) is None
                    and block.text().lstrip().startswith(".") and ":" in block.text())
        self.expose_button.setEnabled(eligible)
        marked = eligible and block.previous().text().strip() == "# @EXPOSE"
        self.expose_button.setText(self.texts("Masquer le champ") if marked else self.texts("Exposer le champ"))
        if hasattr(self, "expose_action"):
            self.expose_action.setEnabled(eligible)
            self.expose_action.setText(
                self.texts("Masquer le champ sous le curseur") if marked
                else self.texts("Exposer le champ sous le curseur"))

    def new_file(self):
        index = self._add_document("")
        self.tabs.setCurrentIndex(index)
        self.editor.setFocus()
        self.window.nodes["status"].setText(self.texts("Nouveau script ouvert"))
        return True

    def open_builder(self):
        from .script_builder import create_builder_dialog

        self.builder_dialog = create_builder_dialog(self)
        return self.builder_dialog

    def _retry_saved_script_watch(self):
        if self._saved_script_watcher.directories() and not self.scripts_dir.is_dir():
            # The ancestor is already watched. Only check for the new library.
            self._saved_script_retry.start()
            return
        self.refresh_saved_scripts()

    def refresh_saved_scripts(self):
        self._saved_script_refresh.stop()
        self._saved_script_retry.stop()
        selected_path = self._selected_script()
        try:
            root = self.scripts_dir.absolute()
            # Watch the nearest existing parent until a new library is created.
            directory = next((str(path) for path in (root, *root.parents) if path.is_dir()), None)
            watched = self._saved_script_watcher.directories()
            subscribed = directory in watched
            if not subscribed:
                if watched:
                    self._saved_script_watcher.removePaths(watched)
                subscribed = directory is not None and self._saved_script_watcher.addPath(directory)
            if not subscribed or directory != str(root):
                self._saved_script_retry.start()
            self._saved_script_library = ScriptLibrary.scan(self.scripts_dir)
            self._saved_script_error = False
        except OSError:
            self._saved_script_library = ScriptLibrary()
            self._saved_script_error = True
        self._render_saved_scripts(selected_path)

    def _filter_saved_scripts(self, _query):
        self._saved_script_page = 0
        self._render_saved_scripts()

    def _change_saved_scripts_page(self, delta):
        self._saved_script_page += delta
        self._render_saved_scripts()

    def _render_saved_scripts(self, selected_path=None):
        library = self.panes.sidebar_catalog
        listing = library.saved_scripts
        paths = self._saved_script_library.matching(library.saved_filter.text())
        if selected_path in paths:
            self._saved_script_page = paths.index(selected_path) // SCRIPT_PAGE_SIZE
        page_count = FileResultPage(paths, SCRIPT_PAGE_SIZE).count
        self._saved_script_page = max(0, min(self._saved_script_page, page_count - 1))
        page = FileResultPage(paths, SCRIPT_PAGE_SIZE, self._saved_script_page)
        for button, delta in ((library.saved_previous, -1), (library.saved_next, 1)):
            button.setVisible(page.count > 1)
            button.setEnabled(page.can_move(delta))
        if self._saved_script_error:
            label = self.texts("Dossier indisponible")
        elif paths:
            label = f"{page.index + 1}/{page.count} · {len(paths)}" if page.count > 1 else self.texts('{} script(s)', len(paths))
        else:
            label = self.texts("Aucun script")
        library.saved_page_label.setText(label)
        library.saved_page_label.setAccessibleName(
            self.texts('Page {} sur {}, {} scripts', page.index + 1, page.count, len(paths)) if paths else label)
        with QSignalBlocker(listing):
            listing.clear()
            for path in page.items:
                label = self._saved_script_library.label(path)
                item = QListWidgetItem(label)
                item.setData(Qt.ItemDataRole.UserRole, path)
                item.setToolTip(str(path))
                listing.addItem(item)
                title = path.name if label == path.name else f"↳ {path.name}"
                attach_action_row(listing, item, title, [
                    ("view", self.texts('Voir {}', label), "view",
                     lambda path=path: self.panes.sidebar_catalog.preview_personal_script(path)),
                    ("load", self.texts('Charger {}', label), "folder",
                     lambda path=path: self.open_file(path)),
                    ("import", self.texts('Importer {}', label), "export",
                     lambda path=path: self.import_file(path)),
                ], stacked=True)
                if path == selected_path:
                    listing.setCurrentItem(item)

    def _selected_script(self) -> Path | None:
        item = self.panes.sidebar_catalog.saved_scripts.currentItem()
        return item.data(Qt.ItemDataRole.UserRole) if item else None

    def load_selected_script(self) -> bool:
        path = self._selected_script()
        return self.open_file(path) if path else False

    def import_selected_script(self) -> bool:
        path = self._selected_script()
        if path is None:
            return False
        return self.import_file(path)

    def insert_saved_value(self, value: str) -> bool:
        cursor = self.editor.textCursor()
        first, last = cursor.selectionStart(), cursor.selectionEnd()
        first_block = self.editor.document().findBlock(first)
        last_block = self.editor.document().findBlock(last)
        if first_block != last_block:
            if any(self._import_kind(number) is not None for number in range(
                    first_block.blockNumber(), last_block.blockNumber() + 1)):
                self.window.nodes["status"].setText(self.texts("Import : seuls les champs exposés sont modifiables"))
                return False
        else:
            kind = self._import_kind(first_block.blockNumber())
            if kind is not None:
                span = (self._public_value_span(first_block) if kind == "public" else
                        self._tree_span(first_block) if kind == "tree" else None)
                if span is None or not span[0] <= first <= last <= span[1]:
                    self.window.nodes["status"].setText(self.texts("Import : seuls les champs exposés sont modifiables"))
                    return False
        cursor.insertText(value)
        self.editor.setFocus()
        return True

    def insert_builtin_script(self, verb) -> bool:
        if not verb.executable:
            self.window.nodes["status"].setText(
                self.texts("{} n'est pas implémenté et ne peut pas être inséré", verb.canonical))
            return False
        cursor = self.editor.textCursor()
        first_block = self.editor.document().findBlock(cursor.selectionStart())
        last_block = self.editor.document().findBlock(cursor.selectionEnd())
        if any(self._import_kind(number) is not None for number in range(
                first_block.blockNumber(), last_block.blockNumber() + 1)):
            self.window.nodes["status"].setText(self.texts("Un script intégré ne peut pas être inséré dans un import"))
            return False
        snippet = self.builtin_script_template(verb)
        prefix = "\n" if cursor.position() and cursor.block().text()[:cursor.positionInBlock()].strip() else ""
        cursor.insertText(prefix + snippet)
        self.editor.setFocus()
        return True

    def builtin_script_template(self, verb) -> str:
        required = [f"    .{preferred_name(attribute, self.language) or attribute.canonical}: "
                    for attribute in self.catalog.attributes(verb)
                    if attribute.required]
        return (preferred_name(verb, self.language) or verb.canonical) + ":\n" + (
            "\n".join(required) if required else "    ")

    def open_dialog(self):
        path = choose_file(self.window, self.texts("Ouvrir un script FAUJA"), self.scripts_dir, "open")
        return self.open_file(path) if path else False

    def open_file(self, path: Path):
        path = path.resolve()
        for index, record in enumerate(self.documents):
            if record.path == path:
                self.tabs.setCurrentIndex(index)
                return True
        try:
            source = path.read_text(encoding="utf-8-sig")
        except OSError as error:
            self.window.nodes["status"].setText(self.texts('Ouverture impossible : {}', error))
            return False
        index = self._add_document(source, path=path)
        self.tabs.setCurrentIndex(index)
        self.window.nodes["status"].setText(self.texts('Ouvert · {}', path.name))
        return True

    def save(self):
        record = self.active
        path = record.path
        if path is None:
            try:
                self.scripts_dir.mkdir(parents=True, exist_ok=True)
            except OSError as error:
                self.window.nodes["status"].setText(self.texts('Dossier de scripts inaccessible : {}', error))
                return False
            path = choose_file(self.window, self.texts("Enregistrer le script"), self.scripts_dir,
                               "save", proposed_name=record.name)
            if path is None:
                return False
            if not path.suffix:
                path = path.with_suffix(".fja")
            path = path.resolve()
            if any(other is not record and other.path == path for other in self.documents):
                self.window.nodes["status"].setText(self.texts("Ce fichier est déjà ouvert dans un autre onglet"))
                return False
        try:
            write_atomic_text(path, record.document.toPlainText())
        except OSError as error:
            self.window.nodes["status"].setText(self.texts('Enregistrement impossible : {}', error))
            return False
        record.path = path
        record.name = path.name
        record.saved_source = record.document.toPlainText()
        self._refresh_labels()
        self.refresh_saved_scripts()
        self.window.nodes["status"].setText(self.texts('Enregistré · {}', path.name))
        return True

    def _confirm_change(self, index: int) -> bool:
        record = self.documents[index]
        if not record.dirty:
            return True
        self.tabs.setCurrentIndex(index)
        answer = ask_unsaved_changes(self.window, record.name)
        if answer == "cancel":
            return False
        return answer != "save" or self.save()

    def _confirm_all_changes(self) -> bool:
        for index in range(len(self.documents)):
            if not self._confirm_change(index):
                return False
        return True

    def close_tab(self, index: int):
        if not 0 <= index < len(self.documents) or not self._confirm_change(index):
            return False
        record = self.documents.pop(index)
        if self.execution_job is not None and self.execution_job.record is record:
            self.cancel_execution()
        if record.result_dialog is not None:
            dialog = record.result_dialog
            record.result_dialog = None
            dialog.close()
            dialog.deleteLater()
        if record.result_view is not None:
            record.result_view.mosaic.set_details_host(None)
            record.result_view.deleteLater()
        page = self.tabs.widget(index)
        with QSignalBlocker(self.tabs):
            self.tabs.removeTab(index)
        page.deleteLater()
        self.current_index = -1
        if not self.documents:
            self._add_document("")
        else:
            self._activate(min(index, len(self.documents) - 1))
        if self.editor.document() is not record.document:
            record.document.deleteLater()
        return True

    def set_feedback(self, *, diagnostics: str, status: str, output: str | None = None,
                     record: ScriptDocument | None = None):
        record = record or self.active
        if record not in self.documents:
            return
        record.diagnostics = diagnostics
        record.default_diagnostics = False
        if output is not None:
            record.output = output
            record.default_output = False
        if record is self.active:
            self.window.nodes["diagnostics"].setText(diagnostics)
            if output is not None:
                self.window.nodes["output"].setPlainText(output)
            changed = self.window.nodes["status"].text() != status
            self.window.nodes["status"].setText(status)
            if changed:
                self.status_motion.pulse()

    def _ensure_result_view(self, record: ScriptDocument) -> ResultView:
        if record.result_view is None:
            record.result_view = ResultView(self.window.nodes["debug_frame"],
                                            value_shelf=self.value_shelf)
            record.result_view.mosaic.apply_preferences(self.preferences)
            record.result_view.mosaic.files.itemSelectionChanged.connect(
                lambda record=record: self._refresh_side_details(record))
            if record.result_content is not None:
                record.result_view.show_content(record.result_content)
            record.result_view.hide()
        return record.result_view

    def _position_result_view(self):
        if not self.documents or self.current_index < 0:
            return
        view = self.active.result_view
        if view is not None and self.active.result_dialog is None:
            view.setGeometry(self.window.nodes["output"].geometry())
            for host in (self.panes.preview_host, self.panes.debug_preview_host):
                if view.mosaic.details.parent() is host:
                    view.mosaic.details.setGeometry(host.rect())

    def _position_result_button(self):
        if hasattr(self, "result_options"):
            frame = self.window.nodes["debug_frame"]
            self.result_options.setGeometry(max(0, frame.width() - 48), 4, 40, 32)

    def set_result_side_by_side(self, enabled: bool):
        self.result_side_by_side = enabled
        self._show_record_result(self.active)

    def _refresh_side_details(self, record: ScriptDocument):
        if (record is not self.active or not hasattr(self, "panes")
                or record.result_dialog is not None
                or record.result_content is None or record.result_content.kind not in {"files", "recognition"}):
            return
        side = self.result_side_by_side
        host = self.panes.preview_host if side else self.panes.debug_preview_host
        other = self.panes.debug_preview_host if side else self.panes.preview_host
        other.hide()
        selected = bool(record.result_view.mosaic.files.selectedItems())
        was_hidden = not host.isVisible()
        host.setVisible(selected)
        if selected and was_hidden:
            if side:
                width = self.panes.editor_splitter.width()
                panel_width = min(self.preferences.preview_width, max(200, width - 200))
                self.panes.editor_splitter.setSizes([max(200, width - panel_width - self.panes.editor_splitter.handleWidth()), panel_width])
            else:
                width = self.panes.debug_splitter.width()
                panel_width = max(480, width * 3 // 5)
                self.panes.debug_splitter.setSizes([max(240, width - panel_width - 14), panel_width])
                height = self.panes.vertical.height()
                wanted = self.preferences.debugger_height
                available = max(1, height - 200)
                self.panes.vertical.setSizes([max(200, height - wanted), min(wanted, available)])
            self._position_result_view()

    def _show_record_result(self, record: ScriptDocument):
        output = self.window.nodes["output"]
        if record.result_dialog is not None:
            output.show()
            record.result_view.show()
            record.result_dialog.show()
            if hasattr(self, "detach_action"):
                self.detach_action.setText(self.texts("Rattacher l’aperçu"))
            if hasattr(self, "panes"):
                self.panes.preview_host.hide()
                self.panes.debug_preview_host.hide()
            return
        content = record.result_content
        if hasattr(self, "detach_action"):
            self.detach_action.setText(self.texts("Détacher l’aperçu"))
        if (record.chatgpt_preview is not None or content is None
                or content.kind not in {"files", "image", "video", "recognition"}):
            if record.result_view is not None:
                record.result_view.mosaic.set_details_host(None)
                record.result_view.hide()
            if hasattr(self, "panes"):
                self.panes.preview_host.hide()
                self.panes.debug_preview_host.hide()
            output.show()
            return
        view = self._ensure_result_view(record)
        side = self.result_side_by_side and content.kind in {"files", "recognition"} and hasattr(self, "panes")
        if view.parent() is not self.window.nodes["debug_frame"]:
            view.hide()
            view.setParent(self.window.nodes["debug_frame"])
        view.mosaic.set_details_host(
            self.panes.preview_host if side else self.panes.debug_preview_host,
            expanded=side)
        if content.kind in {"files", "recognition"}:
            self._refresh_side_details(record)
        else:
            self.panes.preview_host.hide()
            self.panes.debug_preview_host.hide()
        self._position_result_view()
        output.hide()
        view.show()
        view.raise_()
        if hasattr(self, "result_options"):
            self.result_options.raise_()

    def detach_result(self):
        record = self.active
        if record.result_dialog is not None:
            self.attach_result(record)
            return
        view = self._ensure_result_view(record)
        view.mosaic.set_details_host(None)
        view.hide()
        dialog = DetachedResultWindow(record.name, view, self.window)
        from .controller import execute_from_editor

        shortcut = QShortcut(QKeySequence("F5"), dialog)
        shortcut.activated.connect(lambda: execute_from_editor(None, self.window))
        dialog.closed.connect(lambda: self._reattach_result(record, from_close=True))
        record.result_dialog = dialog
        self._show_record_result(record)

    def attach_result(self, record: ScriptDocument):
        self._reattach_result(record, from_close=False)

    def _reattach_result(self, record: ScriptDocument, *, from_close: bool):
        dialog = record.result_dialog
        if dialog is None:
            return
        record.result_dialog = None
        view = record.result_view
        dialog.layout().removeWidget(view)
        view.hide()
        view.setParent(self.window.nodes["debug_frame"])
        if not from_close:
            dialog.close()
        dialog.deleteLater()
        if record in self.documents and record is self.active:
            self._show_record_result(record)

    def present_search_results(self, paths: tuple[Path, ...], reset: bool, record: ScriptDocument):
        """Present worker batches on Qt's thread before execution completes."""
        if record not in self.documents:
            return
        previous = record.result_content
        existing = () if reset or previous is None or previous.kind != "files" else previous.paths
        record.result_content = ResultContent("files", paths=existing + paths)
        view = self._ensure_result_view(record)
        if reset:
            view.show_content(record.result_content)
        else:
            view.mosaic.append_files(paths)
        view.status.setText(self.texts('Recherche en cours… {} fichier(s) trouvé(s)', len(existing) + len(paths)))
        if record is self.active:
            self._show_record_result(record)

    def present_result(self, execution: dict, record: ScriptDocument):
        self.present_result_content(classify_result(execution), record)

    def present_chatgpt_preview(self, text: str | None, record: ScriptDocument):
        if record not in self.documents or text == record.chatgpt_preview:
            return
        update_layout = (record.chatgpt_preview is None) != (text is None)
        record.chatgpt_preview = text
        if record is self.active:
            self.window.nodes["output"].setPlainText(record.output if text is None else text)
            if update_layout:
                self._show_record_result(record)

    def present_result_content(self, content: ResultContent, record: ScriptDocument):
        if record not in self.documents:
            return
        record.result_content = content
        self._ensure_result_view(record).show_content(record.result_content)
        if record is self.active:
            self._show_record_result(record)
            if content.kind == "files" and content.paths:
                record.result_view.mosaic.focus_first_result()

    def result_running(self, record: ScriptDocument):
        if record.result_view is not None:
            record.result_view.mark_running()

    def result_failed(self, record: ScriptDocument, message: str):
        if record.result_content is not None:
            self._ensure_result_view(record).mark_failure(message)
