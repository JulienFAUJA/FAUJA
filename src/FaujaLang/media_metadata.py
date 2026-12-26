# SPDX-License-Identifier: MPL-2.0
"""Propriétés de fichiers et métadonnées média partagées par les interfaces."""

from __future__ import annotations

import mimetypes
import os
import stat
import subprocess
from collections.abc import Callable
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from threading import Event

from softhub_sdk.media_probe import (
    InvalidMediaDuration, MissingMediaDuration, probe_video_duration_seconds,
)

from .types import DimensionsValue, SizeValue


PHOTO_CAPTURE_LABEL = "Prise de vue (EXIF)"


@dataclass(frozen=True)
class CopiedValue:
    name: str
    source: Path
    type_name: str
    value: object
    text: str

    @property
    def label(self) -> str:
        return f"{self.name} · {self.source.name} · {self.text}"


def image_dimensions(path: Path) -> tuple[int, int]:
    """Lit les dimensions PNG, GIF ou JPEG sans décoder l’image entière."""
    from softhub_sdk.image import read_image_dimensions

    try:
        return read_image_dimensions(path)
    except ValueError as error:
        raise ValueError(f"dimensions image indisponibles : {path}") from error


def _file_kind(path: Path, mime: str) -> str:
    if mime.startswith("image/"):
        return "Image"
    if mime.startswith("video/"):
        return "Video"
    if mime.startswith("audio/"):
        return "Audio"
    if mime == "application/pdf" or path.suffix.casefold() == ".pdf":
        return "PDF"
    return "Fichier"


def _date_value(timestamp: float) -> str:
    return datetime.fromtimestamp(timestamp).astimezone().isoformat(timespec="seconds")


def _format_photo_capture_time(value: object) -> str | None:
    if not isinstance(value, str):
        return None
    try:
        date = datetime.strptime(value.strip(), "%Y:%m:%d %H:%M:%S")
    except ValueError:
        return None
    return date.strftime("%d/%m/%Y %H:%M:%S")


def read_photo_capture_time(path: Path) -> str | None:
    """Read the original EXIF capture time without decoding the image pixels."""
    try:
        from PIL import Image
    except ImportError:
        return None
    try:
        with Image.open(path) as image:
            exif = image.getexif()
            # Most cameras store DateTimeOriginal in the EXIF sub-IFD.
            value = exif.get_ifd(0x8769).get(0x9003, exif.get(0x9003))
    except (OSError, SyntaxError, TypeError, ValueError, Image.DecompressionBombError):
        return None
    return _format_photo_capture_time(value)


def collect_file_properties(
    path: Path, *, read_dimensions: Callable[[Path], tuple[int, int] | None] | None = image_dimensions,
) -> tuple[CopiedValue, ...]:
    """Collect the readable typed properties of a result file."""
    source = Path(path)
    values = [
        CopiedValue("Filepath", source, "FILEPATH", str(source), str(source)),
        CopiedValue("Filename", source, "STRING", source.name, source.name),
    ]
    if source.suffix:
        values.append(CopiedValue("Extension", source, "EXT", source.suffix, source.suffix))
    try:
        details = source.stat()
    except (OSError, ValueError):
        return tuple(values)
    if not stat.S_ISREG(details.st_mode):
        return tuple(values)

    dates = (("Date de création", getattr(details, "st_birthtime", None)),
             ("Date de modification", details.st_mtime))
    for name, timestamp in dates:
        if timestamp is None:
            continue
        try:
            text = _date_value(timestamp)
        except (OSError, OverflowError, ValueError):
            continue
        values.append(CopiedValue(name, source, "DATE", text, text))

    mime = mimetypes.guess_type(source.name)[0] or "application/octet-stream"
    kind = _file_kind(source, mime)
    values.append(CopiedValue("Type", source, "FILEKIND", kind, kind))
    size = SizeValue(details.st_size)
    values.append(CopiedValue("Taille", source, "TAILLE", size, size.script_text()))
    if kind == "Image" and read_dimensions is not None:
        try:
            dimensions = read_dimensions(source)
            value = DimensionsValue(*dimensions) if dimensions else None
        except (OSError, ValueError):
            value = None
        if value is not None:
            values.append(CopiedValue("Dimensions", source, "DIMENSIONS", value, value.display_text()))
    return tuple(values)


def spic_metadata(path: Path, cancelled: Event, *, requester: str | None = None) -> dict:
    """Read public SPIC image metadata under the broker's existing authorization."""
    try:
        from softhub_client import Client, HubError
    except ImportError:
        return {}

    if cancelled.is_set() or (requester is not None and not os.environ.get("SOFTHUB_APP_TOKEN")):
        return {}
    client = Client(autostart=False)
    capability = "spic.metadata"
    if requester is not None:
        status = client.authorization_status(capability)
        if status.get("requester") != requester or cancelled.is_set():
            return {}
    try:
        response = client.call(capability, path=str(path))
    except HubError as error:
        if error.code != "authorization_required":
            raise
        request_id = (error.data or {}).get("id")
        if not request_id:
            return {}
        while not cancelled.wait(1):
            status = client.authorization_status(capability)
            if status["state"] == "granted" and not cancelled.is_set():
                response = client.call(capability, path=str(path))
                break
            if status["state"] != "pending" or status.get("id") != request_id:
                return {}
        else:
            return {}
    return response if isinstance(response, dict) and not cancelled.is_set() else {}


def spic_display_fields(details: dict) -> dict[str, str]:
    """Project the documented SPIC metadata into display fields."""
    fields = {}
    width, height = details.get("width"), details.get("height")
    if type(width) is int and type(height) is int and min(width, height) > 0:
        fields["Dimensions"] = DimensionsValue(width, height).display_text()
    for source, label in (("format", "Format"), ("mode", "Mode")):
        if details.get(source):
            fields[label] = str(details[source])
    if isinstance(details.get("tags"), (list, tuple)):
        fields["Tags SPIC"] = ", ".join(map(str, details["tags"])) or "Aucun"
    for group, label in (("exif", "EXIF"), ("other", "Autres")):
        if isinstance(details.get(group), dict):
            for name, value in sorted(details[group].items()):
                if group == "exif" and name == "DateTimeOriginal":
                    capture = _format_photo_capture_time(value)
                    if capture is not None:
                        fields[PHOTO_CAPTURE_LABEL] = capture
                        continue
                fields[f"{label} · {name}"] = str(value)
    return fields


def video_duration(path: Path) -> float:
    """Durée en secondes ; ffprobe est nécessaire pour les conteneurs vidéo."""
    try:
        return probe_video_duration_seconds(path)
    except InvalidMediaDuration as error:
        raise ValueError(f"durée vidéo invalide : {path}") from error
    except (OSError, MissingMediaDuration, subprocess.SubprocessError) as error:
        raise ValueError(f"durée vidéo indisponible : {path}") from error
