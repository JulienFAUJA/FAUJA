# SPDX-License-Identifier: MPL-2.0
"""Credential names on disk; secret values in the operating-system vault."""

from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import re
import tempfile


NAME = re.compile(r"[A-Za-z][A-Za-z0-9_]{0,79}\Z")


class DpapiVault:
    """Encrypt secret files for the current Windows user with DPAPI."""

    def __init__(self, root: Path):
        self.root = Path(root)

    @staticmethod
    def _api():
        try:
            import win32crypt
            return win32crypt
        except ImportError:
            raise RuntimeError("Le chiffrement Windows DPAPI nécessite pywin32") from None

    def _path(self, target: str) -> Path:
        digest = hashlib.sha256(target.encode("utf-8")).hexdigest()
        return self.root / f"{digest}.bin"

    def put(self, target: str, value: str):
        try:
            encrypted = self._api().CryptProtectData(value.encode("utf-8"), None,
                                                      None, None, None, 0)
        except Exception:
            raise RuntimeError("Chiffrement du secret impossible") from None
        self.root.mkdir(parents=True, exist_ok=True)
        descriptor, temporary = tempfile.mkstemp(prefix=".secret-", suffix=".tmp", dir=self.root)
        try:
            with os.fdopen(descriptor, "wb") as stream:
                stream.write(encrypted)
            os.replace(temporary, self._path(target))
        finally:
            if os.path.exists(temporary):
                os.unlink(temporary)

    def get(self, target: str) -> str | None:
        path = self._path(target)
        if not path.exists():
            return None
        try:
            return self._api().CryptUnprotectData(path.read_bytes(), None, None, None, 0)[1].decode("utf-8")
        except Exception:
            raise RuntimeError("Déchiffrement du secret impossible") from None

    def delete(self, target: str):
        self._path(target).unlink(missing_ok=True)


class CredentialCatalog:
    def __init__(self, root: Path, vault=None):
        self.root = Path(root).expanduser().resolve()
        if vault is None:
            vault = DpapiVault(self.root / "vault")
        self.vault = vault

    @property
    def index_path(self) -> Path:
        return self.root / "catalog.json"

    def _target(self, name: str) -> str:
        if not NAME.fullmatch(name):
            raise ValueError("Nom de secret invalide")
        scope = hashlib.sha256(str(self.root).casefold().encode("utf-8")).hexdigest()[:24]
        return f"FAUJA/{scope}/{name.upper()}"

    def names(self) -> tuple[str, ...]:
        if not self.index_path.exists():
            return ()
        data = json.loads(self.index_path.read_text(encoding="utf-8"))
        if (not isinstance(data, dict) or data.get("schema_version") != 1
                or not isinstance(data.get("names"), list)):
            raise ValueError("Catalogue de secrets invalide")
        names = data["names"]
        if any(not isinstance(name, str) or not NAME.fullmatch(name) for name in names):
            raise ValueError("Catalogue de secrets invalide")
        return tuple(names)

    def _write_names(self, names: set[str]):
        self.root.mkdir(parents=True, exist_ok=True)
        payload = json.dumps({"schema_version": 1, "names": sorted(names)}, indent=2)
        descriptor, temporary = tempfile.mkstemp(prefix=".catalog-", suffix=".tmp", dir=self.root)
        try:
            with os.fdopen(descriptor, "w", encoding="utf-8") as stream:
                stream.write(payload + "\n")
            os.replace(temporary, self.index_path)
        finally:
            if os.path.exists(temporary):
                os.unlink(temporary)

    def put(self, name: str, value: str):
        target = self._target(name)
        if not isinstance(value, str) or not value:
            raise ValueError("Valeur secrète requise")
        names = set(self.names())
        self.vault.put(target, value)
        names.add(name.upper())
        self._write_names(names)

    def get(self, name: str) -> str | None:
        target = self._target(name)
        if name.upper() not in self.names():
            return None
        return self.vault.get(target)

    def delete(self, name: str):
        target = self._target(name)
        names = set(self.names())
        self.vault.delete(target)
        names.discard(name.upper())
        self._write_names(names)
