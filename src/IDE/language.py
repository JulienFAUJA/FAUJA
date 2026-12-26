# SPDX-License-Identifier: MPL-2.0
"""Persistent display language for IDE keyword surfaces."""

from __future__ import annotations

import json
import os
import tempfile
from pathlib import Path


from FaujaLang.languages import LANGUAGES, display_spelling


STARTUP_EXAMPLES = {
    "EN": 'UPPER:\n\t.TEXT: "Hello, FAUJA!"',
    "FR": 'MAJUSCULE:\n\t.TEXTE: "Bonjour, FAUJA !"',
    "JA": '大文字:\n\t.テキスト: "こんにちは、FAUJA！"',
    "ES": 'MAYÚSCULAS:\n\t.TEXTO: "¡Hola, FAUJA!"',
    "NL": 'HOOFDLETTERS:\n\t.TEKST: "Hallo, FAUJA!"',
    "SV": 'VERSALER:\n\t.TEXT: "Hej, FAUJA!"',
}


def preferred_name(definition, language: str) -> str | None:
    """Choose one spelling in the user's language, without changing parsing."""
    if (language in ("FR", "EN") and definition.languages and definition.languages[0] == "und"
            and not any(code == language for code, _ in getattr(definition, "translated_names", ()))):
        return definition.canonical
    if local := display_spelling(definition, language):
        return local
    if getattr(definition, "translated_names", ()):
        return display_spelling(definition, "EN") or display_spelling(definition, "FR") or definition.canonical
    if definition.languages and definition.languages[0] == "und":
        return definition.canonical
    if not definition.languages or "und" in definition.languages:
        return definition.canonical
    return None


def local_aliases(definition, language):
    """Offer alternative spellings only when marked for this language."""
    preferred = preferred_name(definition, language)
    return tuple(word for word, code in zip(definition.names, definition.languages)
                 if code == language and word != preferred)


def language_settings(path: Path) -> tuple[str | None, str]:
    if not path.exists():
        return None, ""
    data = json.loads(path.read_text(encoding="utf-8"))
    language = data.get("language") if isinstance(data, dict) else None
    if language not in LANGUAGES:
        raise ValueError("Langue utilisateur invalide")
    preference = data.get("interface", "")
    return language, preference if isinstance(preference, str) and preference not in LANGUAGES else ""


def load_language(path: Path) -> str | None:
    return language_settings(path)[0]


def save_language(path: Path, language: str, *, interface="") -> None:
    if language not in LANGUAGES:
        raise ValueError("Langue utilisateur invalide")
    if interface in LANGUAGES:
        interface = ""
    path.parent.mkdir(parents=True, exist_ok=True)
    descriptor, temporary = tempfile.mkstemp(prefix=".language-", suffix=".tmp", dir=path.parent)
    try:
        with os.fdopen(descriptor, "w", encoding="utf-8") as stream:
            json.dump({"language": language, **({"interface": interface} if interface else {})}, stream)
        os.replace(temporary, path)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)
