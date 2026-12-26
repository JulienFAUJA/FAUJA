# SPDX-License-Identifier: MPL-2.0
"""Raccord des commandes de script aux vues FHUD."""

import json
from .i18n import tr
import inspect
import threading
from dataclasses import dataclass
from pathlib import Path

from FaujaLang import ExecutionCancelled, FaujaError, analyze, execute, validate
from FaujaLang.result_presentation import classify_result
from FaujaLang.imports import ImportError as ScriptImportError, expand_imports
from .intersoftware_execution import run_for_ide
from FaujaLang.execution_plan import plan_script, format_plan
from FaujaLang.script_files import ScriptFileError
from fauja.active_result import wait_for_active_result
from PySide6.QtCore import QObject, Qt, Signal, Slot
from PySide6.QtGui import QTextCursor

from .session import IdeSession


def _feedback(window, *, diagnostics: str, status: str, output: str | None = None, record=None):
    session = getattr(window, "ide_session", None)
    if session is not None:
        session.set_feedback(diagnostics=diagnostics, status=status, output=output, record=record)
        return
    window.nodes["diagnostics"].setText(diagnostics)
    window.nodes["status"].setText(status)
    if output is not None:
        window.nodes["output"].setPlainText(output)


def _show_error(window, error: FaujaError, *, execution: bool, record=None,
                launched_source: str | None = None):
    session = getattr(window, "ide_session", None)
    message = session.texts.diagnostic(error) if session else str(error)
    preserve = execution and record is not None and record.result_content is not None
    _feedback(
        window,
        diagnostics=message,
        status=tr(window, "Erreur de script · voir Débogage"),
        output=None if preserve else message,
        record=record,
    )
    if preserve and session is not None:
        session.result_failed(record, message)
    if record is not None and (session is None or record is not session.active
                               or record.document.toPlainText() != launched_source):
        return
    editor = window.nodes["source"]
    block = editor.document().findBlockByNumber(error.line - 1)
    if block.isValid():
        cursor = QTextCursor(block)
        cursor.movePosition(
            QTextCursor.MoveOperation.Right, QTextCursor.MoveMode.MoveAnchor,
            max(0, error.column - 1),
        )
        editor.setTextCursor(cursor)
        editor.ensureCursorVisible()


def _format_result(value: object, window=None) -> str:
    if isinstance(value, list):
        if not value:
            return tr(window, "Aucun élément trouvé.")
        if all(not isinstance(item, (list, dict)) for item in value):
            return "\n".join(map(str, value))
        return json.dumps(value, ensure_ascii=False, indent=2, default=str)
    return str(value)


@dataclass(frozen=True)
class _RunOutcome:
    result: dict | None = None
    error: Exception | None = None


class _ExecutionJob(QObject):
    """Exécute une copie du script et du catalogue sans toucher aux widgets."""

    completed = Signal(object)
    search_progress = Signal(object, bool)
    reference_progress = Signal(object, int, int)
    chatgpt_progress = Signal()
    active_result_requested = Signal(object, object)

    def __init__(self, session, source: str):
        super().__init__(session)
        self.session = session
        self.record = session.active
        self.source = source
        self.catalog = session.catalog.copy()
        self.cancel_event = threading.Event()
        self._reference_count = 0
        self._chatgpt_lock = threading.Lock()
        self._chatgpt_text = None
        view = self.record.result_view
        self.previous_selection = view.active_path() if view is not None else None
        self.selection = None
        self.completed.connect(self._deliver, Qt.ConnectionType.QueuedConnection)
        self.reference_progress.connect(self._deliver_reference, Qt.ConnectionType.QueuedConnection)
        self.search_progress.connect(self._deliver_search, Qt.ConnectionType.QueuedConnection)
        self.chatgpt_progress.connect(self._deliver_chatgpt, Qt.ConnectionType.QueuedConnection)
        self.active_result_requested.connect(self._show_selection_request, Qt.ConnectionType.QueuedConnection)
        self._runner_thread = threading.Thread(target=self._run, name="FaujaScript", daemon=False)

    def start(self):
        self._runner_thread.start()

    def confirm_selection(self):
        if self.selection is None or self.cancel_event.is_set():
            return False
        view = self.record.result_view
        path = view.active_path() if view is not None else None
        if path is not None:
            selection, self.selection = self.selection, None
            selection.set_result(path)
            self.session.result_running(self.record)
            self.session.set_feedback(diagnostics=self.session.texts("Exécution en cours…"), status=self.session.texts("Exécution reprise"),
                                      record=self.record)
        return True

    def _run(self):
        try:
            path = self.record.path or self.session.scripts_dir / "Sans titre.fja"
            accepts_cancel = "cancel_event" in inspect.signature(execute).parameters
            accepts_progress = "on_search_results" in inspect.signature(execute).parameters
            accepts_selection = "on_active_result" in inspect.signature(execute).parameters
            accepts_chatgpt = "on_chatgpt_text" in inspect.signature(execute).parameters

            def on_active_result(preview):
                previous_selection, self.previous_selection = self.previous_selection, None
                return wait_for_active_result(preview, self.active_result_requested.emit, self.cancel_event,
                                              previous_selection=previous_selection)

            def run_executor(source, catalog, **options):
                if self.cancel_event.is_set():
                    raise ExecutionCancelled("Exécution annulée")
                if accepts_cancel:
                    options["cancel_event"] = self.cancel_event
                if accepts_progress:
                    options["on_search_results"] = self.search_progress.emit
                if accepts_selection:
                    options.setdefault("on_active_result", on_active_result)
                if accepts_chatgpt:
                    options["on_chatgpt_text"] = self._queue_chatgpt
                from FaujaLang.voice_execution import script_voice_scope
                warmup = getattr(self.session, "voice_warmup", None)
                with script_voice_scope(warmup.commands if warmup else None):
                    result = execute(source, catalog=catalog, **options)
                if self.cancel_event.is_set():
                    raise ExecutionCancelled("Exécution annulée")
                return result

            def create_client():
                try:
                    from softhub_client import Client
                    return Client(autostart=False, timeout=5)
                except (ImportError, RuntimeError, OSError, KeyError, TypeError, ValueError):
                    return None

            outcome = _RunOutcome(result=run_for_ide(path, self.source, self.catalog, None,
                                                     client_factory=create_client,
                                                     on_reference_progress=self.reference_progress.emit,
                                                     executor=run_executor,
                                                     cancel_event=self.cancel_event,
                                                     on_active_result=on_active_result if accepts_selection else None))
        except Exception as error:
            outcome = _RunOutcome(error=error)
        try:
            self.completed.emit(outcome)
        except RuntimeError:
            pass  # La fenêtre a été détruite pendant l'exécution.

    def _queue_chatgpt(self, text):
        with self._chatgpt_lock:
            queued = self._chatgpt_text is not None
            self._chatgpt_text = text
        if not queued:
            self.chatgpt_progress.emit()

    @Slot()
    def _deliver_chatgpt(self):
        with self._chatgpt_lock:
            text, self._chatgpt_text = self._chatgpt_text, None
        if (self.session.execution_job is self and not self.cancel_event.is_set()
                and not self.session.close_pending and text is not None):
            self.session.present_chatgpt_preview(text, self.record)

    @Slot(object, int, int)
    def _deliver_reference(self, paths, done, total):
        from FaujaLang.gallery_progress import progress_text
        if (self.session.execution_job is not self or self.session.close_pending
                or self.record not in self.session.documents):
            return
        if not total and not paths:
            self._reference_count = 0
        count = self._reference_count
        if paths:
            self.session.present_search_results(paths, count == 0, self.record)
            count += len(paths)
            self._reference_count = count
        message = progress_text(done, total, count)
        if self.record.result_view is not None:
            self.record.result_view.status.setText(message)
        self.session.set_feedback(diagnostics=message, status=message, record=self.record)

    @Slot(object, bool)
    def _deliver_search(self, paths, reset):
        if (self.session.execution_job is self and not self.cancel_event.is_set()
                and not self.session.close_pending):
            self.session.present_chatgpt_preview(None, self.record)
            self.session.present_search_results(tuple(Path(path) for path in paths), reset, self.record)

    @Slot(object, object)
    def _show_selection_request(self, content, selection):
        session = self.session
        if session.execution_job is not self or self.cancel_event.is_set() or session.close_pending:
            return
        if self.record not in session.documents:
            self.cancel_event.set()
            return
        session.present_chatgpt_preview(None, self.record)
        if content is not None:
            session.present_result_content(content, self.record)
        shown = self.record.result_content
        if shown is None or not (shown.paths or shown.path is not None):
            selection.set_exception(ScriptFileError(self.session.texts("CONSOLE_ACTIF nécessite un résultat de fichier à sélectionner.")))
            return
        self.selection = selection
        instruction = self.session.texts("Sélectionnez un fichier dans les résultats, puis appuyez sur F5.")
        self.record.result_view.status.setText(instruction)
        session.set_feedback(diagnostics=instruction, status=self.session.texts("En attente d’une sélection"), record=self.record)

    @Slot(object)
    def _deliver(self, outcome: _RunOutcome):
        session = self.session
        session.execution_job = None
        session.close_timer.stop()
        session.cancel_button.hide()
        session.cancel_button.setEnabled(True)
        session.present_chatgpt_preview(None, self.record)
        if session.close_pending:
            session.window.close()
            return
        catalog_revision = session.catalog.revision
        for verb in self.catalog.verbs():
            if verb.origin == "user" and session.catalog.resolve_verb(verb.canonical) is None:
                session.catalog.register_verb(verb)
        if session.catalog.revision != catalog_revision:
            session.completion.refresh()
            if session.command_surfaces is not None:
                session.command_surfaces.refresh_builtins()
        if self.record not in session.documents:
            return
        from FaujaLang.extensions import MissingModules
        if session.community and isinstance(outcome.error, MissingModules):
            _feedback(session.window, diagnostics=str(outcome.error), status=str(outcome.error),
                      output=str(outcome.error), record=self.record)
            session.community.manage(outcome.error.modules)
            return
        if isinstance(outcome.error, ExecutionCancelled):
            preserve = self.record.result_content is not None
            _feedback(session.window, diagnostics=self.session.texts("Exécution annulée"),
                      status=self.session.texts("Exécution annulée"),
                      output=None if preserve else self.session.texts("Exécution annulée. Les actions déjà terminées restent effectives."),
                      record=self.record)
            if self._reference_count and preserve:
                self.record.result_view.status.setText(
                    self.session.texts('Recherche arrêtée · {} résultat(s) conservé(s)', self._reference_count))
            elif preserve:
                session.result_failed(self.record, self.session.texts("Exécution annulée. Les actions déjà terminées restent effectives."))
            return
        if isinstance(outcome.error, FaujaError):
            _show_error(session.window, outcome.error, execution=True, record=self.record,
                        launched_source=self.source)
            return
        if outcome.error is not None:
            preserve = self.record.result_content is not None
            message = str(outcome.error)
            if "autorisation FAUJA en attente" in message:
                status = self.session.texts("Autorisation en attente · décider dans SoftHUB")
            elif "accord révoqué" in message or "autorisation refusée" in message:
                status = self.session.texts("Autorisation refusée · voir SoftHUB")
            elif "SoftHUB indisponible" in message or "catalogue SoftHUB indisponible" in message:
                status = self.session.texts("SoftHUB indisponible")
            else:
                status = self.session.texts("Erreur de script · voir Débogage")
            detail = session.texts.diagnostic(outcome.error)
            diagnostic = session.texts("Erreur d'exécution : {}", detail)
            _feedback(session.window, diagnostics=diagnostic, status=status,
                      output=None if preserve else diagnostic, record=self.record)
            if preserve:
                session.result_failed(self.record, detail)
            return
        result = outcome.result
        partials = [value for value in result["results"]
                    if isinstance(value, dict) and value.get("kind") == "reference_comparison"
                    and value.get("status") == "partial"]
        warning = classify_result({"results": partials[-1:]}).text if partials else ""
        _feedback(session.window,
                  diagnostics=warning or self.session.texts('Aucune erreur · {} instruction(s)', result['instruction_count']),
                  status=self.session.texts("Exécution terminée · analyse partielle") if partials else self.session.texts("Exécution terminée"),
                  output="\n".join(_format_result(value, session.window) for value in result["results"]) or self.session.texts("Aucune sortie"),
                  record=self.record)
        session.present_result(result, self.record)
        if session.community:
            session.community.present(self.record, result)


def analyze_from_editor(controller, window):
    plan_text = None
    try:
        source = window.nodes["source"].toPlainText()
        original_source = source
        session = getattr(window, "ide_session", None)
        try:
            source = expand_imports(source, session.path.parent if session and session.path else Path.cwd())
        except ScriptImportError as error:
            raise FaujaError(error.line, 1, str(error)) from error
        result = analyze(source)
        diagnostics = validate(source, session.catalog if session is not None else None)
        if diagnostics:
            first = diagnostics[0]
            raise FaujaError(int(first["line"]), int(first["column"]), str(first["message"]))
        if session is not None:
            path = session.path or session.scripts_dir / 'Sans titre.fja'
            try:
                plan_text = format_plan(plan_script(path, session.catalog,
                                                   source_override=original_source))
            except ScriptFileError as error:
                plan_text = tr(window, 'Plan indisponible : {}', error)
    except FaujaError as error:
        _show_error(window, error, execution=False)
        return
    _feedback(
        window,
        diagnostics=tr(window, 'Syntaxe valide · {} instruction(s)', result['instruction_count']),
        status=tr(window, "Analyse terminée"),
        output=plan_text if session is not None and session.active.result_content is None else None,
    )


def execute_from_editor(controller, window):
    session = getattr(window, "ide_session", None)
    if session is None:
        raise RuntimeError(tr(window, "session IDE absente"))
    if session.execution_job is not None:
        job = session.execution_job
        if job.record is session.active and job.confirm_selection():
            return
        window.nodes["status"].setText(tr(window, "Exécution en cours · attendre le résultat"))
        return
    source = window.nodes["source"].toPlainText()
    job = _ExecutionJob(session, source)
    session.execution_job = job
    session.result_running(job.record)
    session.cancel_button.show()
    session._position_tab_actions()
    session.set_feedback(diagnostics=tr(window, "Exécution en cours…"), status=tr(window, "Exécution en cours"),
                         output=None if job.record.result_content is not None else tr(window, "Exécution en cours…"),
                         record=job.record)
    job.start()
