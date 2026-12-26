# SPDX-License-Identifier: MPL-2.0
"""Réserve de copies typées de la session IDE."""

from __future__ import annotations

from FaujaLang.media_metadata import CopiedValue as CopiedValue
from FaujaLang.types import is_assignable
from fauja.result_metadata import collect_result_file_properties as collect_file_properties


class ValueShelf:
    def __init__(self) -> None:
        self._entries: list[CopiedValue] = []

    @property
    def entries(self) -> tuple[CopiedValue, ...]:
        return tuple(self._entries)

    def add(self, item: CopiedValue) -> None:
        self._entries.append(item)

    def clear(self) -> None:
        self._entries.clear()

    def compatible(self, expected_type: str) -> tuple[CopiedValue, ...]:
        return tuple(item for item in self._entries
                     if is_assignable(item.type_name, expected_type))
