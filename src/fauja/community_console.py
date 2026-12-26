# SPDX-License-Identifier: MPL-2.0
"""Local console and IDE share the same interpreter, catalogue, and extension controls."""
from __future__ import annotations

from pathlib import Path
import shutil

from FaujaLang import execute, parse
from FaujaLang.extension_packages import Packages
from FaujaLang.extensions import ExtensionStore
from FaujaLang.local_commands import compile_local_command
from FaujaLang.commands import expand_word_contexts
from FaujaLang.media_steps import compile_media, matches
from FaujaLang.vision import profile


def photo_script(photo, index=1, background=None):
    def quoted(path):
        return '"' + str(path).replace('"', '""') + '"'
    script = f'EXTRAIRE:\n    .TYPE: PERSONNE\n    .SOURCE: {quoted(photo)}\n    .INDEX: {index}'
    if background:
        script += '\n    .ARRIERE_PLAN: ' + quoted(background)
    return script


def save_png(result, dest):
    with Path(result).open("rb") as source, Path(dest).open("xb") as target:
        shutil.copyfileobj(source, target)


def run(text, store, *, console=False, origin=None, stop=None):
    catalog = store.catalog()
    if console and matches(text):
        stages = compile_media(text)
        if stages[0].action != "person":
            raise ValueError("Ce module multimédia n’est pas installé.")
        text = photo_script(stages[0].value, stages[0].index, stages[1].value if len(stages) > 1 else None)
        console = False
    if console:
        command = text if text.upper().startswith("FAUJA ") else "FAUJA " + text
        program = (compile_local_command(expand_word_contexts(command, catalog), catalog),)
    else:
        program = parse(text)
    return execute(text, catalog, _program=program, cancel_event=stop,
                   file_origin=(lambda line: origin) if origin else None)


def main():
    store = ExtensionStore(profile())
    Packages.from_install(store.home).enable()
    while True:
        try:
            text = input("FAUJA > ").strip()
            if text.casefold() in {"exit", "quit", "quitter"}:
                break
            if text:
                for result in run(text, store, console=True)["results"]:
                    print(result)
        except (KeyboardInterrupt, EOFError):
            break
        except (OSError, ValueError, RuntimeError, ImportError) as error:
            print(error)


if __name__ == "__main__":
    main()
