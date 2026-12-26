# SPDX-License-Identifier: MPL-2.0
"""Conversion explicite entre indices Python et positions UTF-16 de Qt."""


def python_position(source: str, qt_position: int) -> int:
    encoded = source.encode("utf-16-le", errors="surrogatepass")
    if not 0 <= qt_position * 2 <= len(encoded):
        raise ValueError("position Qt hors du texte")
    return len(encoded[:qt_position * 2].decode("utf-16-le", errors="surrogatepass"))


def qt_position(source: str, position: int) -> int:
    if not 0 <= position <= len(source):
        raise ValueError("indice Python hors du texte")
    return len(source[:position].encode("utf-16-le", errors="surrogatepass")) // 2
