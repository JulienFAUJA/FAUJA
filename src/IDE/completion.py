# SPDX-License-Identifier: MPL-2.0
"""Vue Qt des suggestions calculées par FaujaLang."""

from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PySide6.QtCore import QEvent, QObject, Qt, QTimer
from PySide6.QtGui import QColor, QTextCursor
from PySide6.QtWidgets import QListWidget, QListWidgetItem
from shiboken6 import isValid

from FaujaLang import complete
from FaujaLang.directory_completion import with_directory_suggestions
from FaujaLang.euclidean_writing import resolve_layout
from FaujaLang.script_draft import ScriptDraft

from .keyword_badges import (EXECUTABLE_ROLE, STABILITY_ROLE,
                             KeywordSuggestionDelegate)
from .language import preferred_name
from .i18n import for_widget
from .text_positions import python_position, qt_position


class ScriptCompletion(QObject):
    def __init__(self, editor, catalog, language="FR", *, directory_base=Path.cwd):
        super().__init__(editor)
        self.editor = editor
        self.catalog = catalog
        self.language = language
        self._directory_base = directory_base
        self.result = None
        self._source_at_result = ""
        self._document_at_result = None
        self._key_at_result = None
        self._last_request_key = None
        self._last_request_source = None
        self._generation = 0
        self._active_request = None
        self._pending_request = None
        self._closed = False
        self._executor = ThreadPoolExecutor(max_workers=1, thread_name_prefix="FaujaCompletion")
        editor.destroyed.connect(self.close)
        self._poll_timer = QTimer(self)
        self._poll_timer.setInterval(15)
        self._poll_timer.timeout.connect(self._poll_completion)
        self.last_error = None
        self._space_edit = None
        self._template_fields = []
        self._template_document = None
        self.panel = QListWidget(editor)
        self.panel.setObjectName("fauja_completion")
        self.panel.setItemDelegate(KeywordSuggestionDelegate(self.panel))
        self.panel.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.panel.setMaximumHeight(220)
        self.panel.setMinimumWidth(260)
        self.panel.setStyleSheet(
            "QListWidget { background:#09243a; color:#e1f5ff; border:1px solid #31c4e0; }"
            "QListWidget::item:selected { background:#155373; }"
        )
        self.panel.hide()
        self.panel.itemClicked.connect(self.accept)
        editor.textChanged.connect(self.refresh)
        editor.cursorPositionChanged.connect(self.refresh)
        editor.installEventFilter(self)

    def refresh(self, force=False):
        if self._closed:
            return
        source = self.editor.toPlainText()
        cursor = python_position(source, self.editor.textCursor().position())
        key = self._context_key()
        if (not force and key == self._last_request_key
                and source == self._last_request_source):
            return
        self._last_request_key = key
        self._last_request_source = source
        self._generation += 1
        self._pending_request = None
        self._document_at_result = self.editor.document()
        result = None
        if len(source) < 4000:
            result = complete(source, cursor, self.catalog, language=self.language,
                              matching="euclidean", layout="current", local_paths=True)
        if result is None or "path_value_start" in result["context"]:
            self.result = None
            self.panel.hide()
            self._pending_request = (self._generation, key, source,
                                     cursor, self.catalog.copy(), self.language, force, result)
            self._start_pending()
            return
        self.result = result
        self._present(source, cursor, force)

    def _context_key(self):
        try:
            layout = resolve_layout("current")
        except ValueError:
            layout = "unavailable"  # Le moteur conserve son repli lexical existant.
        return (self.editor.document(), self.editor.document().revision(),
                self.editor.textCursor().position(), self.language,
                self.catalog, self.catalog.revision, self._directory_base(), layout)

    @staticmethod
    def _compute(source, cursor, catalog, language, base, layout, result):
        if result is None:
            result = complete(source, cursor, catalog, language=language,
                              matching="euclidean", layout=layout, local_paths=True)
        return with_directory_suggestions(source, result, base)

    def _start_pending(self):
        if self._closed:
            return
        if self._active_request is not None or self._pending_request is None:
            return
        request = self._pending_request
        self._pending_request = None
        _, key, source, cursor, catalog, language, _, result = request
        base, layout = key[-2:]
        future = self._executor.submit(self._compute, source, cursor, catalog,
                                       language, base, layout, result)
        self._active_request = (future, request)
        self._poll_timer.start()

    def _poll_completion(self):
        if self._active_request is None:
            self._poll_timer.stop()
            return
        future, request = self._active_request
        if not future.done():
            return
        self._poll_timer.stop()
        self._active_request = None
        generation, key, source, cursor, _, _, force, _ = request
        try:
            result = future.result()
        except Exception as error:
            self.last_error = str(error)
        else:
            if generation == self._generation and key == self._context_key():
                self.last_error = None
                self.result = result
                self._document_at_result = self.editor.document()
                self._present(source, cursor, force)
                if result.get("commit_directory") and self._space_edit == (key[0], source, cursor):
                    self._space_edit = None
                    self.accept()
        self._start_pending()

    def close(self):
        """Interdit les nouvelles demandes et libère le travail en attente."""
        if self._closed:
            return
        self._closed = True
        self._generation += 1
        self._pending_request = None
        self._poll_timer.stop()
        self._executor.shutdown(wait=False, cancel_futures=True)

    def invalidate(self):
        """Invalide aussi les réponses qui arriveraient après fermeture du panneau."""
        self._generation += 1
        self._pending_request = None
        self._last_request_key = None
        self._last_request_source = None
        self.result = None
        self.panel.hide()
        self._template_fields = []
        self._template_document = None

    def _present(self, source, cursor, force):
        self._source_at_result = source
        self._key_at_result = self._context_key()
        items = [item for item in self.result["suggestions"]
                 if item["kind"] not in {"verb", "attribute"}
                 or item.get("origin") == "user"
                 or item.get("language") in {self.language, "und"}]
        texts = for_widget(self.editor)
        hint = texts.help if texts else lambda key, *args: key.format(*args)
        routing = getattr(self.catalog, "extensions", None)
        if routing is not None and routing.managed:
            for option in items:
                owner = {"NUDENET": "NUDENET", "PERSONNE": "MEDIAPIPE_POSE",
                         "PERSON": "MEDIAPIPE_POSE"}.get(option["canonical"])
                if option.get("origin") == "extension":
                    owner = option["canonical"].partition(".")[0]
                if owner and routing.missing([owner]):
                    from .module_labels import label
                    option["summary"] = " · ".join(filter(None, (label(for_widget(self.editor) or self.language, "inactive_hint"),
                                                                  option.get("summary"))))
        self.result["suggestions"] = items
        if (not force and self.result["replace"]["start"] == cursor
                and not (self.result["kind"] == "value" and items)
                and not (self.result["kind"] == "attribute" and items)):
            self.panel.hide()
            return
        self.panel.clear()
        grouped = any(item.get("group") for item in items)
        if grouped:
            groups = ("OBJECT", "FILE", "IMAGE", "VIDEO")
            ordered = [(group, [item for item in items if item.get("group") == group])
                       for group in groups]
            ordered.extend((group, [item for item in items if item.get("group") == group])
                           for group in dict.fromkeys(item.get("group") for item in items)
                           if group not in groups)
        else:
            ordered = [("", items)]
        for group, suggestions in ordered:
            if not suggestions:
                continue
            if group:
                name = {"OBJECT": "OBJET", "FILE": "FICHIER", "IMAGE": "IMAGE", "VIDEO": "VIDÉO"}.get(group, group)
                title = QListWidgetItem(f"[{hint(name)}]")
                title.setFlags(Qt.ItemFlag.NoItemFlags)
                title.setBackground(QColor("#16445f"))
                title.setForeground(QColor("#8feaff"))
                self.panel.addItem(title)
            for suggestion in suggestions:
                label = suggestion["display_name"]
                if suggestion["summary"]:
                    message = suggestion["summary"]
                    if suggestion.get("origin") == "script":
                        message = hint(message)
                    label += "  ·  " + message
                item = QListWidgetItem(label)
                if suggestion.get("stability") is not None:
                    item.setData(STABILITY_ROLE, suggestion["stability"])
                if suggestion.get("executable") is not None:
                    item.setData(EXECUTABLE_ROLE, suggestion["executable"])
                    if suggestion["executable"] is False:
                        item.setFlags(item.flags() & ~Qt.ItemFlag.ItemIsEnabled
                                      & ~Qt.ItemFlag.ItemIsSelectable)
                item.setData(Qt.ItemDataRole.UserRole, suggestion)
                details = [suggestion["summary"]] if suggestion["summary"] else []
                if suggestion.get("stability"):
                    details.append(hint('Stabilité : {}', hint(suggestion['stability'])))
                if suggestion.get("executable") is not None:
                    details.append(hint("Exécutable") if suggestion["executable"] else hint("Non-implémenté"))
                if suggestion["kind"] == "verb" and suggestion.get("executable") is not False:
                    details.append(hint("Ctrl+Maj+Entrée : champs obligatoires ; Tab/Maj+Tab : champ suivant/précédent"))
                if "compatibility" in suggestion:
                    details.append(hint('Type : {} ; attendu : {}', suggestion['value_type'], suggestion['expected_type']))
                    if suggestion["compatibility"] == "unknown":
                        details.append(hint("Compatibilité à vérifier : type inconnu ou contenu à valider"))
                if details:
                    item.setToolTip("\n".join(details))
                self.panel.addItem(item)
        if not items:
            self.panel.hide()
            return
        enabled_rows = [index for index in range(self.panel.count())
                        if self.panel.item(index).flags() & Qt.ItemFlag.ItemIsEnabled]
        self.panel.setCurrentRow(enabled_rows[0] if enabled_rows else -1)
        point = self.editor.cursorRect().bottomLeft()
        width = min(max(260, self.editor.width() // 2), 500)
        self.panel.setFixedWidth(width)
        self.panel.move(min(point.x(), max(0, self.editor.width() - width)),
                        min(point.y() + 2, max(0, self.editor.height() - self.panel.maximumHeight())))
        self.panel.show()
        self.panel.raise_()

    def accept(self, item=None, *, template=False):
        item = item or self.panel.currentItem()
        if item is None or not isValid(item) or self.result is None:
            return
        suggestion = item.data(Qt.ItemDataRole.UserRole)
        if suggestion is None or suggestion.get("executable") is False:
            return
        source = self.editor.toPlainText()
        position = python_position(source, self.editor.textCursor().position())
        if (self._context_key() != self._key_at_result
                or self.editor.document() is not self._document_at_result
                or position != self.result["cursor"] or source != self._source_at_result
                or suggestion not in self.result["suggestions"]):
            self.panel.hide()
            return
        span = self.result.get("replace")
        start = span.get("start") if isinstance(span, dict) else None
        end = span.get("end") if isinstance(span, dict) else None
        if (type(start) is not int or type(end) is not int
                or not 0 <= start <= end <= len(source)
                or not (start <= position <= end
                        or (position == end + 1 and source[end:end + 1] == ":"))):
            self.invalidate()
            return
        insert = suggestion["insert_text"]
        conversion_voice = self.result["context"].get("conversion_voice")
        fields = []
        if template:
            # Only replace a bare top-level verb, never an existing action body.
            line_start = source.rfind("\n", 0, start) + 1
            line_end = source.find("\n", end)
            line_end = len(source) if line_end < 0 else line_end
            if (suggestion["kind"] != "verb" or source[line_start:start].strip()
                    or source[end:line_end].strip() or source[line_start:start]):
                return
            draft = ScriptDraft("", self.catalog)
            draft.add_action(suggestion["canonical"])
            insert = draft.source.rstrip("\n")
            # Keep the spelling chosen by the author for the verb.
            insert = suggestion["insert_text"] + insert[insert.index(":"):]
            offset = 0
            for line in insert.splitlines(keepends=True):
                if line.lstrip().startswith(".") and line.rstrip().endswith(":"):
                    fields.append(offset + len(line.rstrip("\r\n")))
                offset += len(line)
        if suggestion["kind"] in {"verb", "attribute"} and source[end:end + 1] != ":":
            if not template:
                insert += ":"
        cursor = self.editor.textCursor()
        insertion_position = qt_position(source, start)
        cursor.setPosition(insertion_position)
        cursor.setPosition(qt_position(source, end), QTextCursor.MoveMode.KeepAnchor)
        cursor.beginEditBlock()
        cursor.insertText(insert)
        if suggestion["kind"] == "value" and conversion_voice:
            edited = source[:start] + insert + source[end:]
            self._prefill_voice_output(cursor, edited, start + len(insert), suggestion["canonical"])
        cursor.endEditBlock()
        self._template_fields = []
        self._template_document = self.editor.document() if fields else None
        for offset in fields:
            field = QTextCursor(self.editor.document())
            field.setPosition(insertion_position + qt_position(insert, offset))
            self._template_fields.append(field)
        if fields:
            cursor.setPosition(insertion_position + qt_position(insert, fields[0]))
        self.editor.setTextCursor(cursor)
        self.panel.hide()
        self.editor.setFocus()

    @staticmethod
    def _prefill_voice_output(cursor, source, position, voice=None):
        from fauja.voice_script_edit import conversion_output_edit

        output = conversion_output_edit(source, position, voice)
        if output is None:
            return False
        left, right, replacement = output
        cursor.setPosition(qt_position(source, left))
        cursor.setPosition(qt_position(source, right), QTextCursor.MoveMode.KeepAnchor)
        cursor.insertText(replacement)
        cursor.movePosition(QTextCursor.MoveOperation.Left)
        return True

    def eventFilter(self, watched, event):
        if watched is self.editor and event.type() == QEvent.Type.KeyPress:
            self._space_edit = None
            if event.text() == " " and not self.editor.textCursor().hasSelection():
                source = self.editor.toPlainText()
                position = python_position(source, self.editor.textCursor().position())
                self._space_edit = (self.editor.document(), source[:position] + " " + source[position:], position + 1)
            if (event.key() in (Qt.Key.Key_Tab, Qt.Key.Key_Backtab)
                    and event.modifiers() not in (Qt.KeyboardModifier.NoModifier,
                                                  Qt.KeyboardModifier.ShiftModifier)):
                return False
            if event.key() == Qt.Key.Key_Escape:
                self.invalidate()
                return True
            if (event.key() in (Qt.Key.Key_Return, Qt.Key.Key_Enter)
                    and event.modifiers() == (Qt.KeyboardModifier.ControlModifier
                                              | Qt.KeyboardModifier.ShiftModifier)):
                self.accept(template=True)
                return True
            if (event.key() == Qt.Key.Key_Tab and event.modifiers() == Qt.KeyboardModifier.NoModifier
                    and self.panel.isVisible() and self.result
                    and self.result["context"].get("conversion_voice")):
                self.accept()
                return True
            if (event.key() in (Qt.Key.Key_Tab, Qt.Key.Key_Return, Qt.Key.Key_Enter)
                    and event.modifiers() == Qt.KeyboardModifier.NoModifier and not self.panel.isVisible()):
                cursor = self.editor.textCursor()
                if cursor.block().text().lstrip().upper().startswith(".VOIX"):
                    source = self.editor.toPlainText()
                    if self._prefill_voice_output(cursor, source, python_position(source, cursor.position())):
                        self.editor.setTextCursor(cursor)
                        return True
            if (self._template_fields and self.editor.document() is self._template_document
                    and event.key() in (Qt.Key.Key_Tab, Qt.Key.Key_Backtab)):
                position = self.editor.textCursor().position()
                backwards = event.key() == Qt.Key.Key_Backtab or bool(
                    event.modifiers() & Qt.KeyboardModifier.ShiftModifier)
                targets = []
                for field in self._template_fields:
                    if not field.block().text().lstrip().startswith("."):
                        self._template_fields = []
                        return False
                    target = QTextCursor(field)
                    target.movePosition(QTextCursor.MoveOperation.EndOfBlock)
                    targets.append(target)
                candidates = [target for target in targets if
                              (target.position() < position if backwards
                               else target.position() > position)]
                if candidates:
                    self.editor.setTextCursor(candidates[-1] if backwards else candidates[0])
                    self.panel.hide()
                    return True
                self._template_fields = []
                self.panel.hide()
                return True
            if event.key() == Qt.Key.Key_Space and event.modifiers() == Qt.KeyboardModifier.ControlModifier:
                self.refresh(force=True)
                return True
            if self.panel.isVisible():
                if event.key() in (Qt.Key.Key_Down, Qt.Key.Key_Up):
                    offset = 1 if event.key() == Qt.Key.Key_Down else -1
                    row = self.panel.currentRow()
                    for _ in range(self.panel.count()):
                        row = (row + offset) % self.panel.count()
                        if self.panel.item(row).flags() & Qt.ItemFlag.ItemIsEnabled:
                            self.panel.setCurrentRow(row)
                            break
                    return True
                if event.key() in (Qt.Key.Key_Tab, Qt.Key.Key_Return, Qt.Key.Key_Enter):
                    self.accept()
                    return True
                if event.key() == Qt.Key.Key_Escape:
                    self.invalidate()
                    return True
        return super().eventFilter(watched, event)
