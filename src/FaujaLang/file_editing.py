# SPDX-License-Identifier: MPL-2.0
"""Non-destructive file editing shared by scripts and the live editor."""

from __future__ import annotations

from io import BytesIO
from pathlib import Path
import shutil
import tempfile
from typing import Callable

from .file_ops import _new_target, _path


IMAGE_FORMATS = {".png": "PNG", ".jpg": "JPEG", ".jpeg": "JPEG", ".webp": "WEBP"}


class PreparedFile:
    """One staged result, published only after an explicit commit."""

    def __init__(self, directory, staged: Path, destination: Path, overwrite: bool,
                 original_state):
        self._directory = directory
        self.staged = staged
        self.destination = destination
        self.overwrite = overwrite
        self.original_state = original_state

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self._directory.cleanup()

    def commit(self, check_cancelled: Callable[[], object] | None = None) -> Path:
        from softhub_sdk.artifacts import publish_staged_file
        if self.destination.is_symlink():
            raise ValueError("destination symbolique refusée")
        if self.destination.exists() and not self.overwrite:
            raise ValueError(f"destination existe déjà : {self.destination}")
        current_state = self.destination.stat() if self.destination.exists() else None
        current_state = ((current_state.st_dev, current_state.st_ino, current_state.st_size,
                          current_state.st_mtime_ns) if current_state else None)
        if current_state != self.original_state:
            raise ValueError("destination modifiée depuis la préparation")
        publish_staged_file(self.destination, lambda target: shutil.copyfile(self.staged, target),
                            check_cancelled=check_cancelled, overwrite=self.overwrite)
        return self.destination


class LiveFile:
    """A document and its undo history; disk is touched only by save()."""

    def __init__(self, kind: str, value: object, source: Path | None = None):
        self.kind = kind.upper()
        if self.kind not in {"TEXT", "IMAGE"}:
            raise ValueError(f"type de fichier non pris en charge : {kind}")
        self.source = source
        self._states = [value]
        self._index = 0

    @classmethod
    def open(cls, source: Path, kind: str | None = None) -> "LiveFile":
        if source.is_symlink() or not source.is_file():
            raise ValueError(f"fichier ordinaire introuvable : {source}")
        kind = (kind or ("IMAGE" if source.suffix.lower() in IMAGE_FORMATS else "TEXT")).upper()
        if kind == "TEXT":
            return cls(kind, source.read_text(encoding="utf-8"), source)
        if kind == "IMAGE":
            from PIL import Image
            try:
                with Image.open(source) as opened:
                    opened.load()
                    return cls(kind, opened.convert("RGB"), source)
            except (OSError, ValueError) as error:
                raise ValueError(f"image illisible : {error}") from error
        raise ValueError(f"type de fichier non pris en charge : {kind}")

    @classmethod
    def create(cls, kind: str, *, text: str = "", width: int = 640,
               height: int = 480, color: str = "white") -> "LiveFile":
        kind = kind.upper()
        if kind == "TEXT":
            return cls(kind, text)
        if kind != "IMAGE":
            raise ValueError(f"type de fichier non pris en charge : {kind}")
        if not (1 <= width <= 10000 and 1 <= height <= 10000 and width * height <= 20_000_000):
            raise ValueError("dimensions d'image hors limites")
        from PIL import Image, ImageColor
        return cls(kind, Image.new("RGB", (width, height), ImageColor.getrgb(color)))

    @property
    def value(self):
        return self._states[self._index]

    @property
    def can_undo(self) -> bool:
        return self._index > 0

    @property
    def can_redo(self) -> bool:
        return self._index + 1 < len(self._states)

    def undo(self) -> bool:
        if not self.can_undo:
            return False
        self._index -= 1
        return True

    def redo(self) -> bool:
        if not self.can_redo:
            return False
        self._index += 1
        return True

    def _push(self, value: object) -> None:
        self._states = self._states[:self._index + 1]
        self._states.append(value)
        self._index += 1
        if len(self._states) > 8:
            self._states.pop(0)
            self._index -= 1

    def edit(self, action: str, **options: object) -> None:
        action = action.upper()
        if self.kind == "TEXT":
            text = options.get("TEXT")
            if not isinstance(text, str):
                raise ValueError(".TEXT exige une valeur textuelle")
            if action == "APPEND":
                value = self.value + text
            elif action == "REPLACE":
                find = options.get("FIND")
                if not isinstance(find, str) or not find:
                    raise ValueError(".FIND exige un texte non vide")
                value = self.value.replace(find, text)
            elif action == "SET":
                value = text
            else:
                raise ValueError(f"action texte inconnue : {action}")
            self._push(value)
            return

        from PIL import Image, ImageFilter
        image = self.value
        if action == "GRAYSCALE":
            changed = image.convert("L").convert("RGB")
        elif action == "BLUR":
            radius = float(options.get("RADIUS") or 2)
            if not 0 < radius <= 100:
                raise ValueError(".RADIUS doit être entre 0 et 100")
            changed = image.filter(ImageFilter.GaussianBlur(radius))
        elif action == "EDGE":
            import cv2
            import numpy as np
            gray = (np.asarray(image) if image.mode == "L"
                    else cv2.cvtColor(np.asarray(image.convert("RGB")), cv2.COLOR_RGB2GRAY))
            changed = Image.fromarray(cv2.Canny(gray, 100, 200)).convert("RGB")
        elif action == "ROTATE":
            angle = float(options.get("ANGLE") or 0)
            changed = image.rotate(angle, expand=True)
        elif action == "RESIZE":
            width = int(options.get("WIDTH") or 0)
            height = int(options.get("HEIGHT") or 0)
            if not (1 <= width <= 10000 and 1 <= height <= 10000 and width * height <= 20_000_000):
                raise ValueError("dimensions d'image hors limites")
            changed = image.resize((width, height), Image.Resampling.LANCZOS)
        elif action == "CONVERT":
            mode = str(options.get("MODE") or "").upper()
            if mode == "RGB2GRAY":
                changed = image.convert("L")
            elif mode == "GRAY2RGB":
                changed = image.convert("RGB")
            else:
                raise ValueError(".CONVERT attend RGB2GRAY ou GRAY2RGB")
        elif action == "ANNOTATE":
            import numpy as np
            try:
                from fip_vision import annotation_from_dict, render_annotations
            except ImportError as error:
                raise ValueError("module FiP indisponible dans cet environnement") from error
            annotation = options.get("ANNOTATION")
            if not isinstance(annotation, dict):
                raise ValueError(".ANNOTATION exige un objet JSON FiP")
            changed = Image.fromarray(render_annotations(np.asarray(image), [annotation_from_dict(annotation)]))
        elif action == "LANDMARKS":
            from .pose_overlay import draw_pose
            changed = draw_pose(image, options.get("OBSERVATIONS"))
        else:
            raise ValueError(f"action image inconnue : {action}")
        self._push(changed)

    def preview_png(self) -> bytes:
        if self.kind != "IMAGE":
            raise ValueError("aperçu PNG réservé aux images")
        buffer = BytesIO()
        self.value.save(buffer, format="PNG")
        return buffer.getvalue()

    def prepare(self, destination: Path, *, overwrite: bool = False) -> PreparedFile:
        destination = Path(destination)
        if not destination.parent.is_dir():
            raise ValueError(f"dossier de destination inexistant : {destination.parent}")
        if destination.is_symlink():
            raise ValueError("destination symbolique refusée")
        if destination.exists() and not overwrite:
            raise ValueError(f"destination existe déjà : {destination}")
        original = destination.stat() if destination.exists() else None
        original_state = ((original.st_dev, original.st_ino, original.st_size, original.st_mtime_ns)
                          if original else None)
        directory = tempfile.TemporaryDirectory(prefix=".fauja-edit-", dir=destination.parent)
        staged = Path(directory.name) / destination.name
        try:
            self._write_staged(staged, destination)
        except BaseException:
            directory.cleanup()
            raise
        return PreparedFile(directory, staged, destination, overwrite, original_state)

    def _write_staged(self, staged: Path, destination: Path) -> None:
        if self.kind == "IMAGE":
            format_name = IMAGE_FORMATS.get(destination.suffix.lower())
            if format_name is None:
                raise ValueError("format image attendu : PNG, JPEG ou WEBP")
            self.value.save(staged, format=format_name)
        else:
            staged.write_text(self.value, encoding="utf-8")

    def save(self, destination: Path, *, overwrite: bool = False,
             check_cancelled: Callable[[], object] | None = None) -> Path:
        try:
            with self.prepare(destination, overwrite=overwrite) as prepared:
                prepared.commit(check_cancelled)
        except (OSError, FileExistsError) as error:
            raise ValueError(f"enregistrement impossible : {error}") from error
        self.source = destination
        return destination


def run_file_action(operation: str, options: dict[str, object], base_dir: Path | None,
                    check_cancelled: Callable[[], object] | None = None, *,
                    external_client=None, line: int = 1) -> str:
    """Execute CREATE/MODIFY after syntax validation; return the saved path."""
    kind = str(options.get("TYPE") or "").upper()
    actions = options.get("ACTIONS") or [(options.get("ACTION"), None, options)]
    if not isinstance(actions, list):
        raise ValueError(".ACTION exige un bloc d'actions")
    if kind == "VIDEO" and operation == "MODIFY":
        if len(actions) != 1 or str(actions[0][0]).upper() != "EXTRACT_AUDIO":
            raise ValueError(".TYPE VIDEO prend en charge .ACTION .EXTRACT_AUDIO")
        from .video_editing import extract_audio
        return extract_audio(options.get("SOURCE"), options.get("FILEPATH"), base_dir,
                             check_cancelled)
    if kind not in {"TEXT", "IMAGE"}:
        raise ValueError(".TYPE attend TEXT ou IMAGE, ou VIDEO pour extraire l'audio")
    destination = _path(options.get("FILEPATH"), base_dir, "FILEPATH")
    if operation == "CREATE":
        if options.get("ACTION") is not None or options.get("ACTIONS"):
            raise ValueError("CREATE n'accepte pas .ACTION ; utilisez ensuite MODIFY")
        _new_target(str(destination), None, "FILEPATH")
        doc = LiveFile.create(kind, text=str(options.get("TEXT") or ""),
                              width=int(options.get("WIDTH") or 640),
                              height=int(options.get("HEIGHT") or 480),
                              color=str(options.get("COLOR") or "white"))
    else:
        source = _path(options.get("SOURCE") or options.get("FILEPATH"), base_dir, "SOURCE")
        doc = LiveFile.open(source, kind)
        if not actions or actions[0][0] is None:
            raise ValueError("MODIFY exige .ACTION")
        for action, value, parameters in actions:
            if check_cancelled is not None:
                check_cancelled()
            arguments = dict(options)
            arguments.update(parameters)
            if action == "RESIZE" and value is not None:
                try:
                    width, height = str(value).split(",", 1)
                    arguments.update(WIDTH=int(width.strip()), HEIGHT=int(height.strip()))
                except ValueError as error:
                    raise ValueError(".RESIZE attend largeur,hauteur") from error
            elif action == "CONVERT":
                arguments["MODE"] = value
            elif action in {"SET", "APPEND", "ROTATE", "ANNOTATE"} and value is not None:
                arguments[{"SET": "TEXT", "APPEND": "TEXT", "ROTATE": "ANGLE",
                           "ANNOTATE": "ANNOTATION"}[action]] = value
            if action == "ANNOTATE" and isinstance(arguments.get("ANNOTATION"), str):
                import json
                try:
                    arguments["ANNOTATION"] = json.loads(arguments["ANNOTATION"])
                except ValueError as error:
                    raise ValueError(".ANNOTATE attend un objet JSON FiP") from error
            if action == "REPLACE" and parameters:
                arguments.update(parameters)
            if action == "LANDMARKS":
                if doc.kind != "IMAGE":
                    raise ValueError("LANDMARKS exige une image")
                from .environment import managed_model
                _owner, capability = managed_model("BODY_POSE")
                if external_client is None:
                    raise ValueError("identité applicative FAUJA requise pour BodyPoseReco")
                try:
                    state = external_client.rpc("authorization.status", capability=capability)["state"]
                except (KeyError, TypeError, ValueError, RuntimeError, OSError) as error:
                    raise ValueError(f"vérification du droit BodyPoseReco indisponible : {error}") from error
                if state != "granted":
                    raise ValueError(f"accord révoqué ou manquant : {capability}")
                from .landmark_consent import observe_landmarks
                arguments["OBSERVATIONS"] = observe_landmarks(doc.value, external_client, line)
            doc.edit(str(action), **arguments)
    if check_cancelled is not None:
        check_cancelled()
    doc.save(destination, overwrite=operation == "MODIFY" and doc.source == destination,
             check_cancelled=check_cancelled)
    return str(destination)
