# SPDX-License-Identifier: MPL-2.0
"""Schedule voice preparation from a verb, without submitting the draft."""
from concurrent.futures import ThreadPoolExecutor
import logging
import re

from FaujaLang.core import VOICE_FILE_OPERATIONS


_HEAD = re.compile(r"^[ \t]*(?:FAUJA[ \t]+)?(\w+)(?=[: \t]|$)", re.IGNORECASE)
_VERBS = VOICE_FILE_OPERATIONS | {"LECTURE"}


def voice_draft(line):
    match = _HEAD.match(line)
    return bool(match and match[1].upper() in _VERBS)


def profile_reader():
    from .modux_shared_reader import ModuxVoiceReader
    from .result_speech import ResultReader

    local = ResultReader.from_profile(preload_synthesis=True)
    return ModuxVoiceReader(local) if local is not None else None


class VoiceWarmup:
    """One preparation per UI session. Only execution threads may wait for it."""

    def __init__(self, factory=profile_reader):
        self.factory = factory
        self.executor = ThreadPoolExecutor(max_workers=1, thread_name_prefix="Préparation voix")
        self.pending = None
        self.closed = False

    def observe(self, line):
        if self.pending is None and voice_draft(line):
            self.start()

    def start(self):
        if not self.closed and self.pending is None:
            self.pending = self.executor.submit(self._prepare)

    def _prepare(self):
        reader = None
        try:
            reader = self.factory()
            if reader is not None and reader.preload:
                reader.start()
        except (ImportError, OSError, RuntimeError, ValueError, KeyError, TypeError):
            logging.getLogger(__name__).info("Préparation vocale indisponible", exc_info=True)
        return reader

    def prepared(self):
        if self.pending is not None and not self.pending.cancelled():
            return self.pending.result()
        return None

    def commands(self):
        if (reader := self.prepared()) is not None and reader.preload:
            from modux_voice import voice_folder
            from .voice_commands import VoiceCommands

            return VoiceCommands(reader, voice_folder(reader.settings_directory))
        return None

    def close(self):
        if not self.closed:
            self.closed = True
            self.executor.shutdown(cancel_futures=True)
            if (reader := self.prepared()) is not None:
                reader.close()
