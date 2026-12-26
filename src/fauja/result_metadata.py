# SPDX-License-Identifier: MPL-2.0
"""Common file properties for the terminal gallery and the Qt inspector."""

from datetime import datetime
import mimetypes
from pathlib import Path

from FaujaLang.media_metadata import (
    PHOTO_CAPTURE_LABEL, CopiedValue, collect_file_properties, read_photo_capture_time,
)


def _read_image_dimensions(path: Path) -> tuple[int, int] | None:
    from PySide6.QtGui import QImageReader

    size = QImageReader(str(path)).size()
    return (size.width(), size.height()) if size.isValid() else None


def collect_result_file_properties(path: Path) -> tuple[CopiedValue, ...]:
    """Use the image formats available in the preview's Qt codecs."""
    return collect_file_properties(path, read_dimensions=_read_image_dimensions)


def selected_file_fields(path: Path) -> dict[str, object]:
    """Take a typed snapshot of the properties available to a selected-result script."""
    names = {
        "Filepath": "FILEPATH",
        "Filename": "FILENAME",
        "Extension": "EXT",
        "Type": "TYPE",
        "Date de création": "DATE_CREATED",
        "Date de modification": "DATE_MODIFIED",
        "Taille": "SIZE",
        "Dimensions": "DIMENSIONS",
    }
    return {names[item.name]: item.value for item in collect_result_file_properties(path)}


def display_file_metadata(path: Path, *, dimensions: bool = True) -> dict[str, str]:
    """Format local properties, optionally reading the image header."""
    properties = collect_file_properties(path, read_dimensions=_read_image_dimensions if dimensions else None)
    values = {item.name: item.value for item in properties}
    fields = {"Nom": path.name, "Chemin": str(path)}
    if "Taille" not in values:
        fields["État"] = "Indisponible"
        return fields
    fields["Type"] = mimetypes.guess_type(path.name)[0] or "Fichier"
    fields["Taille"] = f"{values['Taille'].byte_count:,} octets".replace(",", " ")
    if "Extension" in values:
        fields["Format"] = values["Extension"].lstrip(".").upper()
    dates = (("Date de création", "Création du fichier"),
             ("Date de modification", "Modification du fichier"))
    for name, label in dates:
        if name in values:
            fields[label] = datetime.fromisoformat(values[name]).strftime("%d/%m/%Y %H:%M")
    if dimensions and fields["Type"].startswith("image/"):
        capture = read_photo_capture_time(path)
        if capture is not None:
            fields[PHOTO_CAPTURE_LABEL] = capture
    if "Dimensions" in values:
        fields["Dimensions"] = values["Dimensions"].display_text()
    return fields
