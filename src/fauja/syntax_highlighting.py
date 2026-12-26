# SPDX-License-Identifier: MPL-2.0
"""Syntax colors and spans shared by the script editor and terminal."""

import re


SYNTAX_COLORS = {
    "verb": "#71e8ef",
    "attribute": "#d7b2ff",
    "string": "#f5d68b",
    "comment": "#8296a8",
}

_TOKEN_AT_START = (
    ("verb", re.compile(r"^([^\W\d]\w*(?:\.[^\W\d]\w*)*:)")),
    ("attribute", re.compile(r"^[ \t]+(\.[^\W\d]\w*:)")),
)
_STRING = re.compile(r"""("(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*')""")


def syntax_spans(text):
    """Yield the style and character offsets of each colored part of a line."""
    if text.lstrip().startswith("#"):
        yield "comment", 0, len(text)
        return
    for name, pattern in _TOKEN_AT_START:
        match = pattern.match(text)
        if match:
            yield name, *match.span(1)
    for match in _STRING.finditer(text):
        yield "string", *match.span()
