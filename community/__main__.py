# SPDX-License-Identifier: MPL-2.0
"""Entrypoint of the offline Community archive."""
import sys

from fauja import __version__
from fauja.language_cli import main


if __name__ == "__main__":
    args = sys.argv[1:]
    if args == ["--version"]:
        print(__version__)
    else:
        modux = args[:1] == ["modux"]
        if modux:
            args = args[1:]
        try:
            sys.exit(main(args or ["--language-help"], modux=modux, community=True))
        except ModuleNotFoundError as error:
            print(f"Module unavailable in Community Edition / Module indisponible : {error.name}",
                  file=sys.stderr)
            sys.exit(2)
