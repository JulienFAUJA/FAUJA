# SPDX-License-Identifier: MPL-2.0
"""Catalogue d’exemples partagé avec le terminal FAUJA."""

import json
import re

from FaujaLang import translate_script
from FaujaLang.script_examples import ScriptExample, examples_for

__all__ = ["ScriptExample", "examples_for", "example_title", "example_files"]

_LITERAL = re.compile(r'"(?:[^"\\]|\\.)*"|\bSCRIPT\.\w+|#[ \t]*[^\n]*')


def example_title(title, texts):
    prefix = "Cette action s'utilise avec "
    if title.startswith(prefix):
        return texts.help(prefix + "{}", title[len(prefix):])
    return texts.help(title)


def _teaching_names(source, texts, catalog, *, python_example=False):
    """Rename only the sample identifiers maintained with the bundled lessons."""
    from FaujaLang.keyword_locales import ATTRIBUTE_NAMES
    from FaujaLang.translation import spelling

    def name(word):
        if word == "RESULTAT":
            return field("RESULTAT")
        key = "sample." + word
        label = texts.help(key)
        return label if label != key and label.isidentifier() else word

    def field(key):
        return dict(ATTRIBUTE_NAMES[key])[texts.language]

    def line(match):
        head, separator, value = match.groups()
        key = head.lstrip(" \t.")
        if key.startswith(("CORPS.", "VISAGE.")):
            head = head[:-len(key)] + ".".join(name(part) for part in key.split("."))
        elif key in ("SALUER", "VALIDER"):
            head = head[:-len(key)] + name(key)
        elif key == "NOM" and python_example:
            head = head[:-len(key)] + field("NAME")
        if key == field("BASED_ON") and (verb := catalog.resolve_verb(value)):
            value = spelling(verb, texts.language)
        elif key == field("SOURCE") and value.startswith(("MAJUSCULE TEXTE=", "SEARCH FILE.EXT=")):
            from fauja.command_translation import translate_command
            value = translate_command(value, texts.language, catalog)
        elif python_example and value == "saluer":
            value = name("SALUER").lower()
        elif value.startswith("%"):
            value = "%" + name(value[1:])
        elif value.isidentifier():
            value = name(value)
        return head + separator + value

    return re.sub(r"(?m)^([ \t]*[.\w]+)(:[ \t]*)([^\r\n]*)", line, source)


def example_files(files, texts, catalog, *, translate_code=True):
    """Adapt only bundled teaching material. Editor and module source are never passed here."""
    files = tuple(files)
    python_example = any(name.endswith(".py") and "def saluer(nom):" in body for name, body in files)

    def substitute(match):
        value = match[0]
        if value.startswith("#"):
            body = value.lstrip("# \t")
            return value[:-len(body)] + texts.help(body) if body else value
        if not value.startswith('"'):
            return texts.help(value)
        try:
            raw = json.loads(value)
        except ValueError:
            return value
        translated = texts.help(raw)
        return value if translated == raw else json.dumps(translated, ensure_ascii=False)

    def adapt(name, source):
        if not name or name.casefold().endswith(".fja"):
            # This historical wrapper lowers to REGEX. Present the direct form
            # in languages without a translated CHERCHER > REGEX wrapper.
            wrapper = "CHERCHER:\n    .REGEX:\n"
            if texts.language != "FR" and source.startswith(wrapper):
                source = "REGEX:\n" + re.sub(r"(?m)^    ", "", source[len(wrapper):])
                source = translate_script(source, texts.language, catalog)
            elif translate_code:
                try:
                    source = translate_script(source, texts.language, catalog)
                except ValueError:
                    # An imported Python function only exists after configuration.
                    # Translate known top-level blocks without importing that function.
                    blocks = re.split(r"(?m)(?=^[^\s.#][\w.]*:)", source)
                    for index, block in enumerate(blocks):
                        try:
                            blocks[index] = translate_script(block, texts.language, catalog)
                        except ValueError:
                            continue
                    source = "".join(blocks)
            source = _teaching_names(source, texts, catalog, python_example=python_example)
            source = _LITERAL.sub(substitute, source)
        else:
            body = source.rstrip("\r\n")
            local = texts.help(body)
            source = (local if local != body else _LITERAL.sub(substitute, body)) + source[len(body):]
            if python_example and "def saluer(nom):" in source:
                from FaujaLang.keyword_locales import ATTRIBUTE_NAMES
                function = texts.help("sample.SALUER").lower()
                parameter = dict(ATTRIBUTE_NAMES["NAME"])[texts.language].lower()
                if function.isidentifier():
                    source = source.replace("def saluer(nom):", f"def {function}({parameter}):")
                    source = source.replace("{nom}", "{" + parameter + "}")
        return texts.help(name), source

    return tuple(adapt(name, source) for name, source in files)
