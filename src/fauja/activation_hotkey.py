# SPDX-License-Identifier: MPL-2.0
"""Raccourci Windows explicite pour réactiver l'IDE, sans exécuter de script."""
from __future__ import annotations

import ctypes
from ctypes import wintypes
import itertools
import json
from pathlib import Path
import re
import sys

from PySide6.QtCore import QAbstractNativeEventFilter, QTimer

_IDS = itertools.count(0x5000)
_MODIFIERS = {"CTRL": 2, "ALT": 1, "SHIFT": 4}


def parse_hotkey(value: str) -> tuple[str, int, int]:
    if not isinstance(value, str):
        raise ValueError("Le raccourci doit être du texte")
    if not value.strip():
        return "", 0, 0
    parts = [part.strip().upper() for part in value.split("+")]
    modifiers, key = parts[:-1], parts[-1]
    if (not modifiers or len(set(modifiers)) != len(modifiers)
            or any(part not in _MODIFIERS for part in modifiers)
            or not set(modifiers) & {"CTRL", "ALT"}):
        raise ValueError("Utilisez Ctrl et/ou Alt, éventuellement Maj (Shift), puis une touche")
    if re.fullmatch(r"[A-Z0-9]", key):
        vk = ord(key)
    elif re.fullmatch(r"F(?:[1-9]|10|11)", key):
        vk = 0x70 + int(key[1:]) - 1
    else:
        raise ValueError("Touche attendue : A–Z, 0–9 ou F1–F11 ; F12 et Windows sont réservés")
    canonical = "+".join([name.title() for name in _MODIFIERS if name in modifiers] + [key])
    return canonical, sum(_MODIFIERS[part] for part in modifiers), vk


def load_hotkey(path: Path) -> str:
    if not path.exists():
        return ""
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict) or set(value) != {"activation_hotkey"}:
        raise ValueError("Configuration du raccourci invalide")
    return parse_hotkey(value["activation_hotkey"])[0]


class _WindowsAPI:
    def __init__(self):
        if sys.platform != "win32":
            raise OSError("Le raccourci global nécessite Windows")
        self.library = ctypes.WinDLL("user32", use_last_error=True)
        self.library.RegisterHotKey.argtypes = [wintypes.HWND, ctypes.c_int, wintypes.UINT, wintypes.UINT]
        self.library.RegisterHotKey.restype = wintypes.BOOL
        self.library.UnregisterHotKey.argtypes = [wintypes.HWND, ctypes.c_int]
        self.library.UnregisterHotKey.restype = wintypes.BOOL

    def register(self, identifier, modifiers, key):
        if not self.library.RegisterHotKey(None, identifier, modifiers | 0x4000, key):
            raise ctypes.WinError(ctypes.get_last_error())

    def unregister(self, identifier):
        if not self.library.UnregisterHotKey(None, identifier):
            raise ctypes.WinError(ctypes.get_last_error())


class ActivationHotkey(QAbstractNativeEventFilter):
    def __init__(self, app, callback, *, api=None):
        super().__init__()
        self.app, self.callback, self.api = app, callback, api
        self.identifier = None
        self.sequence = ""
        self.closed = False
        app.installNativeEventFilter(self)

    def configure(self, value: str):
        if self.closed:
            raise RuntimeError("Le raccourci est fermé")
        sequence, modifiers, key = parse_hotkey(value)
        if sequence == self.sequence:
            return
        if sequence and self.api is None:
            self.api = _WindowsAPI()
        identifier = next(_IDS) if sequence else None
        if identifier is not None:
            if identifier > 0xBFFF:
                raise RuntimeError("Identifiants de raccourcis épuisés ; relancez l'IDE")
            self.api.register(identifier, modifiers, key)
        try:
            if self.identifier is not None:
                self.api.unregister(self.identifier)
        except OSError:
            if identifier is not None:
                self.api.unregister(identifier)
            raise
        self.identifier, self.sequence = identifier, sequence

    def save(self, value: str, path: Path):
        from fhud.core.storage import atomic_json
        previous = self.sequence
        self.configure(value)
        try:
            atomic_json(path, {"activation_hotkey": self.sequence})
        except OSError:
            self.configure(previous)
            raise

    def nativeEventFilter(self, event_type, message):
        if (not self.closed and self.identifier is not None
                and bytes(event_type) in {b"windows_generic_MSG", b"windows_dispatcher_MSG"}):
            native = wintypes.MSG.from_address(int(message))
            if native.message == 0x0312 and native.wParam == self.identifier:
                QTimer.singleShot(0, self._activate)
                return True, 0
        return False, 0

    def _activate(self):
        if not self.closed and self.identifier is not None:
            self.callback()

    def close(self):
        if self.closed:
            return
        if self.identifier is not None:
            self.api.unregister(self.identifier)
        self.identifier = None
        self.sequence = ""
        self.closed = True
        self.app.removeNativeEventFilter(self)
