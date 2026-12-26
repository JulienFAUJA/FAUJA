# SPDX-License-Identifier: MPL-2.0
"""Validated persistent display defaults for the IDE."""
from dataclasses import asdict, dataclass
from pathlib import Path
from fhud.core.storage import Preferences, atomic_json


RANGES = {
    "debugger_height": (180, 2000), "preview_width": (200, 2500),
    "sidebar_width": (120, 1200), "thumbnail_min": (32, 512),
    "thumbnail_max": (32, 512), "thumbnail_initial": (32, 512), "page_size": (1, 1000),
}


@dataclass(frozen=True)
class IdePreferences:
    debugger_height: int = 450
    preview_width: int = 640
    sidebar_width: int = 170
    thumbnail_min: int = 64
    thumbnail_max: int = 192
    thumbnail_initial: int = 96
    page_size: int = 48

    def __post_init__(self):
        for name, (minimum, maximum) in RANGES.items():
            value = getattr(self, name)
            if type(value) is not int or not minimum <= value <= maximum:
                raise ValueError(f"Valeur invalide pour {name} : {minimum} à {maximum}")
        if not self.thumbnail_min <= self.thumbnail_initial <= self.thumbnail_max:
            raise ValueError("Miniatures : le minimum doit être ≤ à la taille initiale, elle-même ≤ au maximum.")


def load_preferences(path: Path) -> IdePreferences:
    payload = Preferences(path).get("display", {})
    if not isinstance(payload, dict):
        raise ValueError("Préférences d’affichage invalides")
    unknown = set(payload) - set(RANGES)
    if unknown:
        raise ValueError("Préférences d’affichage inconnues : " + ", ".join(sorted(unknown)))
    return IdePreferences(**payload)


def save_preferences(value: IdePreferences, path: Path) -> None:
    atomic_json(path, {"display": asdict(value)})
