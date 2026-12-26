# SPDX-License-Identifier: MPL-2.0
"""Check the real desktop translation files without Qt, network or package installs."""
from __future__ import annotations

import argparse
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from IDE.i18n import ROOT as LOCALES, read_file, verify_messages
from FaujaLang.languages import LANGUAGES

SHIPPED = {group: tuple(code.lower() for code in LANGUAGES) for group in ("ide", "help", "setup")}
_JAPANESE = re.compile(r"[\u3040-\u30ff\u3400-\u9fff]")
_PHRASE = re.compile(r"[^\W\d_]{3,}\s+[^\W\d_]{2,}")
# Existing examples of a Python definition, an identifier, a product name and an address.
_JAPANESE_TECHNICAL = {"NOM_DU_SECRET", "MapChecker", "CONTACT@EXEMPLE.FR",
                       'def encadrer(texte, bord="*"):\n    return bord + texte + bord'}


def language_issues(code, messages, previous):
    """Spot wrong scripts and copied sentences without guessing the language of short labels."""
    if code not in LANGUAGES:
        return
    for key, value in messages.items():
        japanese = bool(_JAPANESE.search(value))
        if (code == "JA" and not japanese and key not in _JAPANESE_TECHNICAL
                or code != "JA" and japanese
                or code != "ES" and re.search("[¡¿ñÑ]", value)):
            yield key, "unexpected writing system"
        elif _PHRASE.search(value):
            for other, values in previous.items():
                if other != code and values.get(key) == value:
                    yield key, f"same sentence as {other}"


def check(directory, *, drafts=False):
    errors = 0
    for group, required in SHIPPED.items():
        folder = directory / group
        try:
            _, reference = read_file(folder / "fr.json")
            if not reference:
                raise ValueError("empty reference")
        except (ValueError, OSError, RecursionError) as exc:
            print(f"{group}/fr.json · {exc}")
            errors += 1
            continue
        paths = {folder / (code + ".json") for code in required}
        paths.update(folder.glob("*.json"))
        previous = {}
        for path in sorted(paths):
            name = path.relative_to(directory).as_posix()
            try:
                native_name, messages = read_file(path)
                valid, issues = verify_messages(path, messages, reference)
                print(f"{name} · {native_name} · {len(valid)}/{len(reference)}")
                code = path.stem.upper()
                if code in LANGUAGES:
                    if native_name != LANGUAGES[code]:
                        print(f"  error · expected {LANGUAGES[code]}")
                        errors += 1
                    for key, reason in language_issues(code, valid, previous):
                        print(f"  error · {reason} · {key!r}")
                        errors += 1
                    previous[code] = valid
                for issue in issues:
                    warning = drafts and issue.reason == "missing" and path.stem not in required
                    errors += int(not warning)
                    level = "warning" if warning else "error"
                    for key in issue.keys:
                        print(f"  {level} · {issue.reason} · {key!r}")
            except (ValueError, OSError, RecursionError) as exc:
                print(f"{name} · error · {exc}")
                errors += 1
    return int(errors > 0)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", nargs="?", type=Path, default=LOCALES)
    parser.add_argument("--drafts", action="store_true", help="Allow missing texts in additional languages.")
    args = parser.parse_args()
    sys.exit(check(args.directory, drafts=args.drafts))
