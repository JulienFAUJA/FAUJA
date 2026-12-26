# SPDX-License-Identifier: MPL-2.0
"""Prefill the output field of a voice conversion script."""

import json
import re

from FaujaLang.core import FaujaError, _read_value
from FaujaLang.voice_catalog import cloned_voice_names

from FaujaLang.voice_paths import voice_output_prefix


def conversion_output_edit(source, position, voice=None):
    line_start = source.rfind("\n", 0, position) + 1
    header = list(re.finditer(r"(?m)^[^\s#][^\n]*", source[:line_start]))
    if not header or header[-1].group().strip().casefold() != "convertir_voix:":
        return None
    field = re.match(r"([ \t]+)\.VOIX[ \t]*:([^\r\n]*)", source[line_start:], re.IGNORECASE)
    if field is None:
        return None
    indent = field[1]
    if voice is None:
        try:
            value = _read_value(field[2], 1, 1)
        except FaujaError:
            return None
        if not value:
            return None
        voice = next((name for name in cloned_voice_names() if name.casefold() == value.casefold()), None)
        if voice is None:
            return None
    next_action = re.search(r"(?m)^[^\s#]", source[line_start:])
    block_end = line_start + next_action.start() if next_action else len(source)
    block_start = header[-1].end()
    pattern = rf"(?im)^{re.escape(indent)}\.SORTIE[ \t]*:([^\r\n]*)"
    output = re.search(pattern, source[block_start:block_end])
    literal = json.dumps(voice_output_prefix(voice), ensure_ascii=False)
    if output:
        current = output[1].strip()
        if current not in {"", '""', "''"}:
            return None
        left, right = (block_start + offset for offset in output.span(1))
        replacement = " " + literal
    else:
        left = right = source.find("\n", position)
        if left == -1:
            left = right = len(source)
        replacement = "\n" + indent + ".SORTIE: " + literal
    return left, right, replacement
