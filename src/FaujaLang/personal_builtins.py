# SPDX-License-Identifier: MPL-2.0
"""Persistent, local Python-backed keywords. Loading a profile never runs Python code."""

from __future__ import annotations

import ast
from contextlib import closing
from dataclasses import asdict, dataclass, replace
import json
from pathlib import Path
import re
import sqlite3
import sys
from uuid import uuid4

from .catalog import AttributeDef, Catalog, VerbDef, key
from .environment import config_path
from .languages import LANGUAGES
from .types import check_result, result_type as normalize_result_type
from .python_imports import _parameters
from .core import RETIRED_FILTER_VERBS
from .script_forms import SCRIPT_FORMS


ORIGIN = "user-builtin"
_NAME = re.compile(r"[^\W\d]\w*")
_MAX_SOURCE = 128_000


def inspect_source(source):
    """Recognise one plain function without evaluating defaults or importing modules."""
    if not source.strip() or len(source) > _MAX_SOURCE:
        raise ValueError("Collez une fonction Python de moins de 128 000 caractères.")
    try:
        tree = ast.parse(source, filename="<builtin FAUJA>")
        compile(tree, "<builtin FAUJA>", "exec")
    except (SyntaxError, UnicodeError) as error:
        raise ValueError(str(error)) from error
    statements = tree.body
    if ast.get_docstring(tree, clean=False) is not None:
        statements = statements[1:]
    if len(statements) != 1 or not isinstance(statements[0], ast.FunctionDef):
        raise ValueError("Collez une seule fonction synchrone. Placez ses imports dans son corps.")
    function = statements[0]
    args = function.args
    named = (*args.args, *args.kwonlyargs)
    if (function.name.startswith("__") or function.decorator_list
            or function.returns is not None or function.type_params
            or args.posonlyargs or args.vararg or args.kwarg
            or any(arg.annotation is not None for arg in named)):
        raise ValueError("Utilisez des paramètres nommés, sans annotation, décorateur ni arguments variadiques.")
    try:
        for node in (*args.defaults, *(n for n in args.kw_defaults if n is not None)):
            ast.literal_eval(node)
    except (ValueError, TypeError, SyntaxError) as error:
        raise ValueError("Les valeurs par défaut doivent être des littéraux Python.") from error
    return function.name, _parameters(function, bound=False)


@dataclass(frozen=True)
class Translation:
    language: str
    name: str
    arguments: tuple[str, ...]
    description: str = ""
    help: str = ""
    argument_help: tuple[str, ...] = ()
    tutorial: str = ""


@dataclass(frozen=True)
class PersonalBuiltin:
    id: str
    revision: int
    source: str
    interpreter: str
    translations: tuple[Translation, ...]
    result_type: str = "ANY"

    def translation(self, language):
        return next((item for item in self.translations if item.language == language),
                    self.translations[0])


def new_builtin(source, translations, environment="", *, result_type="ANY"):
    from .python_runtime import resolve_venv_interpreter

    inspect_source(source)
    if environment.strip():
        _, executable = resolve_venv_interpreter(environment)
    elif getattr(sys, "frozen", False):
        raise ValueError("Indiquez le dossier d’un venv Python pour cette installation de FAUJA.")
    else:
        executable = Path(sys.executable).absolute()
    return PersonalBuiltin(uuid4().hex, 0, source, str(executable), tuple(translations),
                           normalize_result_type(result_type))


def _name(raw):
    name = raw.strip().upper()
    if not _NAME.fullmatch(name) or not raw.strip().isidentifier() or key(raw.strip()) != key(name):
        raise ValueError(f"Nom FAUJA incompatible : {raw!r}. Utilisez des lettres, chiffres ou soulignés.")
    return name


def _spellings(pairs):
    languages = {}
    for name, language in pairs:
        languages[name] = language if name not in languages else "und"
    return tuple(languages), tuple(languages.values())


def _add(catalog, entry):
    _, parameters = inspect_source(entry.source)
    texts = entry.translations
    if not texts or len({t.language for t in texts}) != len(texts):
        raise ValueError("Choisissez une langue distincte par traduction.")
    for item in texts:
        if (item.language not in LANGUAGES or len(item.arguments) != len(parameters)
                or len(item.argument_help) not in {0, len(parameters)}):
            raise ValueError("Renseignez un nom d’attribut pour chaque argument Python.")
    primary = texts[0]
    names, verb_languages = _spellings((_name(t.name), t.language) for t in texts)
    existing = {key(name.upper()) for verb in catalog.verbs()
                if verb.app == "fauja" for name in (*verb.names, verb.canonical)}
    for name in names:
        if name in RETIRED_FILTER_VERBS or name in SCRIPT_FORMS:
            raise ValueError(f"Nom de mot-clé réservé : {name}")
        if key(name) in existing:
            raise ValueError(f"Nom de mot-clé déjà utilisé : {name}")
    ret = catalog.resolve_attribute(catalog.resolve_verb("UPPER"), (), "RETURN")
    seen = set(ret.names) | {ret.canonical}
    attributes = []
    for index, parameter in enumerate(parameters):
        spellings, field_languages = _spellings((_name(t.arguments[index]), t.language) for t in texts)
        if seen.intersection(spellings):
            raise ValueError(f"Attribut répété ou réservé : {', '.join(spellings)}")
        seen.update(spellings)
        attributes.append(AttributeDef(
            spellings[0], spellings, primary.argument_help[index] if primary.argument_help else "",
            required=parameter.required,
            translated_names=tuple((t.language, _name(t.arguments[index])) for t in texts),
            languages=field_languages, localized_summaries=tuple(
                (t.language, t.argument_help[index]) for t in texts if t.argument_help
            ),
        ))
    verb = VerbDef(names[0], names, ORIGIN, primary.description, (*attributes, ret),
                   executable=True, languages=verb_languages, result_type=normalize_result_type(entry.result_type),
                   translated_names=tuple((t.language, _name(t.name)) for t in texts),
                   localized_summaries=tuple((t.language, t.description) for t in texts))
    catalog.register_verb(verb)
    catalog.personal_builtins[verb.canonical] = entry


def script_value(value):
    from .command_words import CommandSyntaxError, lex_words, read_value

    try:
        tokens = lex_words(value)
        parsed, end = read_value(tokens, 0, value)
    except CommandSyntaxError:
        return value
    return parsed if end == len(tokens) else value


def call_builtin(entry, verb, values, cancel_event, *, cwd=None):
    from .python_runtime import _run_request

    function, parameters = inspect_source(entry.source)
    fields = tuple(attr for attr in verb.attributes if attr.canonical != "RETURN")
    arguments = {parameter.name: values[field.canonical] for parameter, field in zip(parameters, fields)
                 if field.canonical in values}
    for parameter, field in zip(parameters, fields):
        if parameter.required and parameter.name not in arguments:
            raise ValueError(f".{field.canonical} obligatoire")
    request = {"source": entry.source, "function": function, "arguments": arguments}
    value = _run_request(Path(entry.interpreter), request, cancel_event, cwd=cwd)
    return check_result(value, verb.result_type)


def _decode(payload):
    data = json.loads(payload)
    data["translations"] = tuple(Translation(**{
        **item, "arguments": tuple(item["arguments"]),
        "argument_help": tuple(item.get("argument_help", ())),
    }) for item in data["translations"])
    return PersonalBuiltin(**data)


class BuiltinProfile:
    def __init__(self, path=None):
        self.path = Path(path).absolute() if path is not None else config_path().with_name("personal-builtins.sqlite")

    @staticmethod
    def _entries(connection):
        return tuple(_decode(row[0]) for row in connection.execute(
            "SELECT payload FROM personal_builtin ORDER BY rowid"))

    def entries(self):
        if not self.path.is_file():
            return ()
        with closing(sqlite3.connect(self.path.as_uri() + "?mode=ro", uri=True)) as connection:
            try:
                return self._entries(connection)
            except sqlite3.OperationalError as error:
                if "no such table" not in str(error):
                    raise
                return ()

    def catalog(self, base=None, *, entries=None):
        catalog = base.copy() if base is not None else Catalog()
        for entry in self.entries() if entries is None else entries:
            _add(catalog, entry)
        return catalog

    def save(self, entry):
        from .python_runtime import compile_builtin

        self.catalog(entries=(entry,))
        compile_builtin(entry.interpreter, entry.source)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with closing(sqlite3.connect(self.path)) as connection, connection:
            connection.execute("BEGIN IMMEDIATE")
            connection.execute("CREATE TABLE IF NOT EXISTS personal_builtin "
                               "(id TEXT PRIMARY KEY, payload TEXT NOT NULL)")
            entries = self._entries(connection)
            current = next((item for item in entries if item.id == entry.id), None)
            if entry.revision != (current.revision if current else 0):
                raise ValueError("Ce mot-clé a changé. Rouvrez sa fiche avant de l’enregistrer.")
            saved = replace(entry, revision=entry.revision + 1)
            self.catalog(entries=(*(item for item in entries if item.id != entry.id), saved))
            connection.execute(
                "INSERT INTO personal_builtin VALUES (?, ?) "
                "ON CONFLICT(id) DO UPDATE SET payload=excluded.payload",
                (saved.id, json.dumps(asdict(saved), ensure_ascii=False)),
            )
        return saved


def load_catalog(profile):
    try:
        return profile.catalog(), ""
    except (ValueError, OSError, sqlite3.Error, TypeError, KeyError) as error:
        return Catalog(), f"Profil des mots-clés indisponible : {error}"
