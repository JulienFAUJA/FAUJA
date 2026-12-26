# SPDX-License-Identifier: MPL-2.0
"""File-based UI and learning resources. This module has no Qt dependency.

Keep the command language independent of the interface. Only translate application
strings. Never look up editor contents, file names, output or third-party text.
"""
from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
import json
from pathlib import Path
import re
from string import Formatter

ROOT = Path(__file__).with_name("locales")
GROUPS = ("ide", "help", "setup")
_CODE = re.compile(r"[a-zA-Z]{2,3}(?:[-_][a-zA-Z0-9]{2,8})*")
_MAX_SIZE = 4 * 1024 * 1024


def _unique(items):
    result = {}
    for key, value in items:
        if key in result:
            raise ValueError(f"{key!r} × 2")
        result[key] = value
    return result


def _fields(text):
    """Treat format specifiers as part of the public interface of a string."""
    return Counter((field, spec, conv) for _, field, spec, conv in Formatter().parse(text)
                   if field is not None)


def _paths(directory):
    if not directory or not directory.is_dir() or directory.is_symlink() or directory.is_junction():
        return ()
    return sorted(directory.glob("*.json"))


def read_file(path):
    if (path.is_symlink() or path.is_junction() or not path.is_file()
            or not _CODE.fullmatch(path.stem) or path.stat().st_size > _MAX_SIZE):
        raise ValueError(path.name)
    data = json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=_unique)
    if not isinstance(data, dict) or set(data) != {"name", "messages"}:
        raise ValueError("name, messages")
    name = data["name"]
    if not isinstance(name, str) or not name.strip() or len(name) > 80 or not name.isprintable():
        raise ValueError("name")
    if not isinstance(data["messages"], dict):
        raise ValueError("messages")
    return name.strip(), data["messages"]


@dataclass(frozen=True)
class Issue:
    file: Path
    reason: str
    keys: tuple[str, ...]


def verify_messages(path, messages, reference):
    """Reject invalid strings individually. Missing keys remain visible to authors."""
    valid, bad = {}, []
    for key, text in messages.items():
        if key not in reference:
            continue
        try:
            if (not isinstance(text, str) or not text.strip() or "\0" in text
                    or _fields(text) != _fields(reference[key])
                    or (key == "syntax.guide" and not _valid_blocks(text, reference[key]))):
                bad.append(key)
            else:
                valid[key] = text
        except ValueError:
            bad.append(key)
    issues = [Issue(path, reason, tuple(keys)) for reason, keys in (
        ("missing", sorted(reference.keys() - messages.keys())),
        ("invalid", bad),
        ("unused", sorted(messages.keys() - reference.keys())),
    ) if keys]
    return valid, issues


def _valid_blocks(text, original):
    tags = re.findall(r"^\[\[/?code\]\]$", text, flags=re.MULTILINE)
    return tags == ["[[code]]", "[[/code]]"] * original.count("[[code]]")


@lru_cache(maxsize=3)
def _defaults(group):
    return {path.stem.upper(): read_file(path) for path in _paths(ROOT / group)}


def default_messages(group, language):
    packs = _defaults(group)
    return packs.get(language, packs.get("EN", ("", {})))[1]


def label_table(prefix):
    return {key[len(prefix):]: {code: messages[key] for code, (_, messages) in _defaults("setup").items()}
            for key in default_messages("setup", "FR") if key.startswith(prefix)}


def _format(text, args, values):
    return text.format(*args, **values) if args or values else text


@lru_cache(maxsize=1)
def _diagnostic_templates():
    # Match the most specific bundled templates first, without interpreting a
    # translator's edits or an exception as code or as a regular expression.
    keys = [key for key in default_messages("help", "FR")
            if "{}" in key and "{}{}" not in key and "\n" not in key]
    return tuple((key, re.compile("(.+?)".join(re.escape(part) for part in key.split("{}"))))
                 for key in sorted(keys, key=lambda s: -len(s.replace("{}", ""))))


class Translations:
    """One user profile. User files overlay bundled resources, never each other."""

    def __init__(self, home, language, preference=""):
        self.folder = Path(home) / "translations"
        self.reload()
        self.select(language, preference)

    def reload(self):
        self.issues = []
        self.packs = {group: _defaults(group).copy() for group in GROUPS}
        for group, packs in self.packs.items():
            reference = default_messages(group, "FR")
            try:
                paths = _paths(self.folder / group)
            except OSError as exc:
                self.issues.append(Issue(self.folder / group, "read", (str(exc),)))
                continue
            for path in paths:
                code = path.stem.upper()
                try:
                    name, raw = read_file(path)
                    valid, problems = verify_messages(path, raw, reference)
                except (ValueError, OSError, RecursionError) as exc:
                    self.issues.append(Issue(path, "read", (str(exc),)))
                    continue
                self.issues.extend(problems)
                if valid:
                    fallback = packs[code][1] if code in packs else {}
                    packs[code] = (name, {**fallback, **valid})
        self.interfaces = {code: pair[0] for code, pair in self.packs["ide"].items()}
        self.extra_interfaces = {code: name for code, name in self.interfaces.items()
                                 if code not in _defaults("help")}

    def select(self, language, preference=""):
        self.language = language
        # A previous choice among the built-in languages must never override a
        # new one. Only a separate, community-supplied interface may be previewed.
        self.preference = preference if preference in self.extra_interfaces else ""
        self.interface = self.preference or (language if language in self.interfaces else "EN")

    def get(self, group, code, key, *args, **values):
        entry = self.packs[group].get(code)
        if entry and key in entry[1]:
            return _format(entry[1][key], args, values)
        # A partial community UI falls back to the currently selected language.
        fallback = self.packs[group].get(self.language)
        words = fallback[1] if fallback else default_messages(group, "EN")
        return _format(words.get(key, key), args, values)

    def __call__(self, key, *args, **values):
        return self.get("ide", self.interface, key, *args, **values)

    def help(self, key, *args):
        return self.get("help", self.language, key, *args)

    def setup(self, key, *args, **values):
        return self.get("setup", self.interface, key, *args, **values)

    def diagnostic(self, error):
        """Format native script errors while retaining the position and user-supplied values."""
        if hasattr(error, "line") and hasattr(error, "column") and hasattr(error, "message"):
            return self.help("Ligne {}, colonne {} : {}", error.line, error.column,
                             self.diagnostic(error.message))
        message = str(error)
        if not message or len(message) > 2048:
            return message
        if message in default_messages("help", "FR"):
            return self.help(message)
        # A suggestion is an optional part of a diagnostic, translated independently.
        base, join, hint = message.partition(" · vouliez-vous ")
        if join:
            return self.diagnostic(base) + self._message(join + hint)
        return self._message(message)

    def _message(self, message):
        for key, pattern in _diagnostic_templates():
            if match := pattern.fullmatch(message):
                parts = list(match.groups())
                if (key in {"Ligne {}, colonne {} : {}", "ligne {}, colonne {} : {}", "ligne {} : {}",
                            "{}, ligne {} : {}", "dans {} appelée ligne {} : {}"}
                        and len(parts[-1]) < len(message)):
                    parts[-1] = self.diagnostic(parts[-1])
                return self.help(key, *parts)
        return message

    def prepare_folder(self):
        """Seed editable copies only on request, preserving every existing file."""
        for group in GROUPS:
            target = self.folder / group
            if (self.folder.is_symlink() or self.folder.is_junction()
                    or target.is_symlink() or target.is_junction()):
                raise ValueError(str(target))
            target.mkdir(parents=True, exist_ok=True)
            for original in _paths(ROOT / group):
                try:
                    with (target / original.name).open("xb") as dest:
                        dest.write(original.read_bytes())
                except FileExistsError:
                    pass
        return self.folder


def for_widget(widget):
    """Follow the widget's ownership chain, so two windows can use different locales."""
    while widget is not None:
        if isinstance(widget, Translations):
            return widget
        session = getattr(widget, "ide_session", None)
        texts = getattr(session, "texts", None) or getattr(widget, "texts", None)
        if isinstance(texts, Translations):
            return texts
        widget = widget.parentWidget() if hasattr(widget, "parentWidget") else None
    return None


def tr(widget, key, *args, **values):
    texts = for_widget(widget)
    return texts(key, *args, **values) if texts else _format(key, args, values)
