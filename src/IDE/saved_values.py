# SPDX-License-Identifier: MPL-2.0
"""Valeurs nommées de l'explorateur, conservées sans dépendance Qt."""

from __future__ import annotations

import ast
from dataclasses import asdict, dataclass
import json
from pathlib import Path
import re


VALUE_KINDS = ("Fichier", "Dossier", "Texte", "Nombre", "Booléen")
NUMBER = re.compile(r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?")
FIELD_NAME = re.compile(r"\.?[^\W\d][\w.]*")


@dataclass(frozen=True)
class SavedValue:
    name: str
    kind: str
    value: str

    def __post_init__(self):
        if (not isinstance(self.name, str) or not self.name.strip()
                or self.kind not in VALUE_KINDS
                or not isinstance(self.value, str) or not self.value.strip()):
            raise ValueError("Nom, type et valeur valides requis")

    @property
    def script_value(self) -> str:
        if self.kind in ("Fichier", "Dossier", "Texte"):
            escaped = self.value.replace("\\", "\\\\").replace('"', '\\"')
            return f'"{escaped}"'
        return self.value


def value_at_code_position(line: str, column: int) -> tuple[str, str] | None:
    """Lit une valeur d'attribut sous le clic droit et propose son type."""
    field, separator, raw = line.partition(":")
    if not separator or not FIELD_NAME.fullmatch(field.strip()) or column <= len(field):
        return None
    raw = raw.strip()
    if not raw:
        return None
    try:
        value = ast.literal_eval(raw) if raw[0] in {'"', "'"} else raw
    except (SyntaxError, ValueError):
        value = raw.strip("\"'")
    if not isinstance(value, str) or not value:
        return None
    name = field.strip().lstrip(".").upper()
    from FaujaLang.vocabulary import ATTRIBUTES, spellings
    if name in {"DESTINATION", "DIRECTORY", "DOSSIER"} or name in spellings("DESTINATION", ATTRIBUTES)[0]:
        return "Dossier", value
    if name in {"FILEPATH", "FICHIER", "FILE"} or name in spellings("FILEPATH", ATTRIBUTES)[0]:
        return "Fichier", value
    if value.casefold() in {"true", "false"}:
        return "Booléen", value.casefold()
    if NUMBER.fullmatch(value):
        return "Nombre", value
    return "Texte", value


def load_values(path: Path) -> list[SavedValue]:
    try:
        entries = json.loads(path.read_text(encoding="utf-8")).get("values", [])
    except (OSError, ValueError, AttributeError, TypeError):
        return []
    if not isinstance(entries, list):
        return []
    values = []
    for entry in entries:
        try:
            values.append(SavedValue(**entry))
        except (TypeError, ValueError):
            continue
    return values


def save_values(path: Path, values: list[SavedValue]) -> None:
    from .atomic_file import write_text

    path.parent.mkdir(parents=True, exist_ok=True)
    write_text(path, json.dumps({"values": [asdict(value) for value in values]},
                                ensure_ascii=False, indent=2))
