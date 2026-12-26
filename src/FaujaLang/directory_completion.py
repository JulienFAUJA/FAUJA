# SPDX-License-Identifier: MPL-2.0
"""Local path suggestions for script editing and word-form commands."""

from __future__ import annotations

from functools import lru_cache
from heapq import nsmallest
from math import dist
import os
from pathlib import Path, PureWindowsPath
import re

from .command_words import lex_words
from .euclidean_writing import KeyboardGeometry, resolve_layout


_SEPARATORS = (os.sep, os.altsep) if os.altsep else (os.sep,)
_SCRIPT_LIST_ITEM = re.compile(
    r"""\[\s*(?:(?:"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*')\s*,\s*)*(?P<opening>["'])"""
)


@lru_cache(maxsize=32)
def _subdirectories(parent: Path, modified_ns: int) -> tuple[str, ...]:
    names = []
    with os.scandir(parent) as entries:
        for entry in entries:
            try:
                if entry.is_dir() and all(char.isprintable() for char in entry.name):
                    names.append(entry.name)
            except OSError:
                continue
    return tuple(sorted(names, key=lambda name: (name.casefold(), name)))


def _path_characters(value: str, quote: str):
    """Yield decoded characters with offsets into the original script value."""
    index = len(quote)
    while index < len(value):
        char = value[index]
        if char == quote:
            break
        end = index + 1
        if quote and char == "\\" and value[end:end + 1] in {quote, "\\"}:
            char = value[end]
            end += 1
        yield char, index, end
        index = end


def script_list_path_start(prefix: str) -> int | None:
    """Locate the string currently being written in a script path list."""
    match = _SCRIPT_LIST_ITEM.match(prefix)
    if match is None:
        return None
    start = match.start("opening")
    item = prefix[start:]
    last = max((end for _, _, end in _path_characters(item, item[0])), default=1)
    return start if last == len(item) else None


def with_directory_suggestions(source: str, result: dict, base: Path) -> dict:
    """Fill a path request by reading the immediate parent on a worker thread."""
    value_start = result["context"].get("path_value_start")
    if value_start is None:
        return result
    # The line terminator and the closing quote stay outside the replacement.
    line_end = source.find("\n", value_start)
    value = source[value_start:line_end if line_end >= 0 else len(source)].removesuffix("\r")
    quote = value[:1] if value.startswith(('"', "'")) else ""
    cursor = result["cursor"] - value_start
    start = end = len(quote)
    typed = ""
    parent_text = ""
    separator = os.sep
    existing_separator = False
    for char, raw_start, raw_end in _path_characters(value, quote):
        if raw_end <= cursor:
            if char in _SEPARATORS:
                parent_text += typed + char
                typed = ""
                separator = char
                start = raw_end
            else:
                typed += char
        elif raw_start < cursor:
            return result
        elif char in _SEPARATORS:
            existing_separator = True
            break
        end = raw_end
    if not start <= cursor <= end or (not parent_text and Path(typed).drive):
        return result

    if " " in typed and cursor == end and not existing_separator:
        keyboard = _path_keyboard("current")
        path = parent_text + typed
        try:
            parent, fragment, sep = _resolve_shorthand(path, keyboard, True, base)
            candidates = _lookahead(parent, fragment, sep, keyboard, True, directory_base=base)
            commit = path.endswith(" ") and (not fragment or len(candidates) == 1)
            if not fragment:
                candidates = [parent]
            elif not candidates and parent != parent_text:
                matches = _path_choices(base / parent, fragment.rstrip(" "), keyboard, True, None, 25)
                candidates = [parent + name + sep for _, _, name, _ in matches]
            if candidates:
                items = []
                for candidate in candidates[:25]:
                    insert = candidate
                    if quote:
                        insert = insert.replace("\\", "\\\\").replace(quote, "\\" + quote)
                    items.append({"canonical": candidate, "kind": "value", "insert_text": insert,
                                  "display_name": candidate, "summary": "Dossier", "origin": "filesystem"})
                return {**result, "kind": "value", "suggestions": items, "commit_directory": commit,
                        "replace": {"start": value_start + len(quote), "end": value_start + cursor}}
            if typed.endswith(" ") and not any(
                    os.path.normcase(name).startswith(os.path.normcase(typed))
                    for name in _directory_names(base / parent_text)):
                typed = typed.rstrip(" ")
        except (OSError, ValueError, RuntimeError):
            return result

    include_files = result["context"].get("path_list_files", False)
    try:
        parent = base / parent_text
        if include_files:
            keyboard = _path_keyboard("current")
            entries = [(name, is_dir) for _, _, name, is_dir in _path_choices(
                parent, typed, keyboard, False, None, 30)]
        else:
            prefix = os.path.normcase(typed)
            entries = [(name, True) for name in _subdirectories(parent, parent.stat().st_mtime_ns)
                       if os.path.normcase(name).startswith(prefix)]
    except (OSError, ValueError):
        return result
    suggestions = []
    for name, is_dir in entries:
        if existing_separator and not is_dir:
            continue
        insert = name + (separator if is_dir and not existing_separator else "")
        if quote:
            insert = insert.replace("\\", "\\\\").replace(quote, "\\" + quote)
        elif name.startswith(('"', "'", '%')) and not parent_text:
            continue  # Here the parser would interpret a quote or a reference instead.
        suggestions.append({"canonical": name, "kind": "value", "insert_text": insert,
                            "display_name": name + (separator if is_dir else ""),
                            "summary": "Dossier" if is_dir else "Fichier",
                            "origin": "filesystem"})
        if len(suggestions) == 30:
            break
    return {**result, "kind": "value", "suggestions": suggestions,
            "replace": {"start": value_start + start, "end": value_start + end}}


def _word_path(raw: str) -> tuple[str, str] | None:
    if "\n" in raw or "\r" in raw:
        return None
    if not raw.startswith(('"', "'")):
        return "", raw
    token, *rest = lex_words(raw, partial=True)
    return None if token.closed or rest else (raw[0], token.value)


def _split_path(typed: str) -> tuple[str, str, str]:
    split = max(typed.rfind(separator) for separator in _SEPARATORS)
    separator = typed[split] if split >= 0 else os.sep
    return typed[:split + 1], typed[split + 1:], separator


def _drive_root(typed: str) -> str | None:
    letter = typed.removesuffix(":").upper()
    if os.name != "nt" or len(letter) != 1 or not "A" <= letter <= "Z":
        return None
    root = f"{letter}:{os.sep}"
    return root if Path(root).is_dir() else None


def parent_word_path(raw):
    """Return one level above the directory currently shown for a path field."""
    parsed = _word_path(raw)
    if parsed is None:
        return None
    opening_quote, typed = parsed
    parent, _, _ = _split_path(typed)
    if not parent or (Path(parent).is_absolute() and Path(parent).parent == Path(parent)):
        return None
    previous, _, _ = _split_path(parent.rstrip("/\\"))
    quote = opening_quote or '"'
    return quote + previous.replace(quote, quote * 2)


def complete_word_drive_roots(raw):
    """Offer Windows drives when leaving an empty path or a filesystem root."""
    parsed = _word_path(raw)
    list_drives = getattr(os, "listdrives", None)
    if parsed is None or list_drives is None:
        return []
    quote, typed = parsed
    path = PureWindowsPath(typed)
    if typed and (not path.is_absolute() or path.parent != path):
        return []
    separator = "/" if typed.endswith("/") else "\\"
    try:
        drives = sorted(list_drives(), key=str.casefold)
    except OSError:
        return []
    options = []
    for drive in drives:
        label = drive.rstrip("/\\") + separator
        text = label if quote else '"' + label
        options.append((text, len(quote) - len(raw), label))
    return options


@lru_cache(maxsize=2)
def _keyboard_vectors(layout: str) -> dict:
    keyboard = KeyboardGeometry.from_layout(layout)
    return {char: keyboard.vector(char) for char in keyboard.positions}


def _path_keyboard(layout: str) -> dict:
    try:
        return _keyboard_vectors(resolve_layout(layout))
    except ValueError:
        return _keyboard_vectors("azerty")


def _path_rank(name: str, typed: str, keyboard: dict) -> float | None:
    name, typed = os.path.normcase(name), os.path.normcase(typed)
    if name == typed:
        return 0
    if name.startswith(typed):
        return 1
    if not 2 <= len(typed) <= len(name):
        return None
    pairs = ((actual.upper(), wanted.upper()) for actual, wanted in zip(typed, name))
    mismatches = ((actual, wanted) for actual, wanted in pairs if actual != wanted)
    mismatch = next(mismatches, None)
    if mismatch is None:
        return 1
    actual, wanted = mismatch
    if actual not in keyboard or wanted not in keyboard or next(mismatches, None) is not None:
        return None
    distance = dist(keyboard[actual], keyboard[wanted])
    return 1 + distance if distance <= 1.5 else None


def _directory_names(parent: Path) -> tuple[str, ...]:
    return _subdirectories(parent, parent.stat().st_mtime_ns)


def _commit_component(parent: str, typed: str, separator: str, keyboard: dict,
                      folders_only: bool, base=Path(".")) -> str | None:
    if not typed or typed.endswith(" "):
        return None
    root = _drive_root(typed) if not parent else None
    if root and typed.endswith(":"):
        return root

    directory = base / Path(parent or ".").expanduser()
    names = _directory_names(directory)
    literal_prefix = os.path.normcase(typed + " ")
    if any(os.path.normcase(name).startswith(literal_prefix) for name in names):
        return None

    ranked = nsmallest(2, ((rank, name) for name in names
                           if (rank := _path_rank(name, typed, keyboard)) is not None))
    if not root and not ranked:
        return None
    if not folders_only:
        with os.scandir(directory) as entries:
            if any(os.path.normcase(entry.name).startswith(literal_prefix) for entry in entries):
                return None
    if root:
        return None if ranked and ranked[0][0] == 0 else root
    rank, name = ranked[0]
    # Commit only an exact match, a unique literal prefix, or a unique nearby name.
    if len(ranked) > 1 and (rank > 1 or ranked[1][0] <= 1):
        return None
    return parent + name + separator


def _resolve_shorthand(typed: str, keyboard: dict, folders_only: bool, base=Path(".")) -> tuple[str, str, str]:
    parent, prefix, separator = _split_path(typed)
    start = 0
    for index, char in enumerate(prefix):
        if char != " ":
            continue
        expanded = _commit_component(parent, prefix[start:index], separator, keyboard, folders_only, base)
        if expanded is not None:
            parent = expanded
            start = index + 1
    return parent, prefix[start:], separator


def _lookahead(parent, prefix, separator, keyboard, folders_only, extensions=None, directory_base=Path(".")):
    """Follow ambiguous siblings only as far as the components actually typed."""
    parts = prefix.rstrip(" ").split(" ")
    if len(parts) < 2 or not all(parts):
        return []
    states = [(parent, "")]
    for index, part in enumerate(parts):
        following = []
        for base, pending in states:
            segment = pending + part
            directory = directory_base / Path(base or ".").expanduser()
            last = index == len(parts) - 1
            try:
                # A space may still belong to a single filesystem name.
                if not last or prefix.endswith(" "):
                    if _path_choices(directory, segment + " ", {}, folders_only, extensions, 1):
                        following.append((base, segment + " "))
                        continue
                matches = _path_choices(directory, segment, keyboard, folders_only or not last,
                                        extensions, 257)
            except (OSError, ValueError, RuntimeError):
                continue
            if len(matches) > 256:
                return []
            if matches:
                best = matches[0][0]
                for rank, _, name, is_directory in matches:
                    if rank > 1 and best <= 1:
                        break
                    if is_directory or not prefix.endswith(" "):
                        following.append((base + name + (separator if is_directory else ""), ""))
            if len(following) > 256:
                return []
        states = following
    if any(pending for _, pending in states):
        return []
    return sorted({path for path, _ in states})


def expand_word_path(raw: str, *, layout: str = "current", folders_only: bool = False) -> str | None:
    """Commit a path ending in an ASCII space and keep its opening quote."""
    path = _word_path(raw)
    if path is None or not path[1].endswith(" "):
        return None
    quote, typed = path
    quote = quote or '"'
    try:
        keyboard = _path_keyboard(layout)
        parent, prefix, separator = _resolve_shorthand(typed, keyboard, folders_only)
        if prefix:
            paths = _lookahead(parent, prefix, separator, keyboard, folders_only)
            if len(paths) != 1:
                return None
            parent = paths[0]
    except (OSError, ValueError, RuntimeError):
        return None
    return quote + parent.replace(quote, quote * 2)


def _ranked_entries(entries, prefix, keyboard, extensions):
    for entry in entries:
        if not entry.name.isprintable():
            continue
        rank = _path_rank(entry.name, prefix, keyboard)
        if rank is None:
            continue
        try:
            directory = entry.is_dir()
            if not directory and (not entry.is_file() or
                    (extensions is not None and Path(entry.name).suffix.casefold() not in extensions)):
                continue
        except OSError:
            continue
        yield rank, entry.name.casefold(), entry.name, directory


def _path_choices(directory, prefix, keyboard, folders_only, extensions, limit):
    if folders_only:
        return nsmallest(limit, ((rank, name.casefold(), name, True)
                                 for name in _directory_names(directory)
                                 if (rank := _path_rank(name, prefix, keyboard)) is not None))
    with os.scandir(directory) as entries:
        return nsmallest(limit, _ranked_entries(entries, prefix, keyboard, extensions))


def complete_word_path(raw, *, folders_only=False, extensions=None, tail="", layout="current"):
    """Complete the current local path component, preserving its opening quote."""
    path = _word_path(raw)
    if path is None:
        return []
    opening_quote, typed = path
    quote = opening_quote or '"'
    if tail not in ("", quote):
        return []

    def choice(name, label):
        encoded_parent = parent.replace(quote, quote * 2)
        if not opening_quote:
            return quote + encoded_parent + name, -len(raw), label
        if parent == original_parent:
            return name, 1 + len(encoded_parent) - len(raw), label
        return encoded_parent + name, 1 - len(raw), label

    original_parent, _, _ = _split_path(typed)
    keyboard = _path_keyboard(layout)
    try:
        parent, prefix, separator = _resolve_shorthand(typed, keyboard, folders_only)
        paths = _lookahead(parent, prefix, separator, keyboard, folders_only, extensions)
        if paths:
            choices = []
            for path in paths[:25]:
                text = path.replace(quote, quote * 2)
                if not opening_quote:
                    text = quote + text
                if not path.endswith(separator) and not tail:
                    text += quote + " "
                choices.append((text, len(opening_quote) - len(raw), path))
            return choices
        drives = []
        if not parent:
            if root := _drive_root(prefix):
                drives.append(choice(root, root))
            if Path(prefix).drive:
                return drives
        directory = Path(parent or ".").expanduser().absolute()
        limit = 25 - len(drives)
        matching = _path_choices(directory, prefix, keyboard, folders_only, extensions, limit)
        if not matching and prefix.endswith(" ") and (shortened := prefix.rstrip(" ")):
            # Space was ambiguous. Let Tab select a directory for the prefix.
            matching = _path_choices(directory, shortened, keyboard, folders_only, extensions, limit)
        choices = drives
        for _, _, label, directory in matching:
            name = label.replace(quote, quote * 2)
            if directory:
                name += separator
                label += separator
            elif not tail:
                name += quote + " "
            choices.append(choice(name, label))
    except (OSError, ValueError, RuntimeError):
        return []
    return choices
