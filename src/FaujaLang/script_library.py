# SPDX-License-Identifier: MPL-2.0
"""Inventaire et filtre des fichiers .fja de la bibliothèque personnelle."""

from collections import defaultdict
import ntpath
import re
from os import scandir
from pathlib import Path, PurePosixPath, PureWindowsPath
from tempfile import TemporaryDirectory
from unicodedata import combining, normalize


SCRIPT_PAGE_SIZE = 20
_INVALID_NAME = re.compile(r'[<>:"/\\|?*\x00-\x1f\x7f-\x9f\u2028\u2029]')


def _search_key(value):
    return "".join(char for char in normalize("NFKD", value.casefold()) if not combining(char))


def _reserved_name(name):
    isreserved = getattr(ntpath, "isreserved", None)
    return isreserved(name) if isreserved is not None else PureWindowsPath(name).is_reserved()


def _script_name(name):
    name = name.strip()
    basename = name[:-4] if name.casefold().endswith(".fja") else name
    if not basename or basename.endswith((".", " ")) or _INVALID_NAME.search(name):
        raise ValueError("Choisissez un nom de script sans chemin ni caractère réservé.")
    if _reserved_name(name):
        raise ValueError("Ce nom de script est réservé par Windows.")
    return basename, name if name.casefold().endswith(".fja") else name + ".fja"


def _check_cancelled(cancel_event):
    if cancel_event is not None and cancel_event.is_set():
        from .core import ExecutionCancelled

        raise ExecutionCancelled()


def save_new_script(root: Path, name: str, source: str, *, cancel_event=None) -> Path:
    """Publie un script dans la bibliothèque sous un nom de fichier explicite."""
    from .file_ops import write_text_file

    _check_cancelled(cancel_event)
    _, filename = _script_name(name)
    folder = Path(root).expanduser().resolve()
    folder.mkdir(parents=True, exist_ok=True)
    text = source if source.endswith("\n") else source + "\n"
    return Path(write_text_file(filename, text, base_dir=folder,
                                check_cancelled=lambda: _check_cancelled(cancel_event)))


def save_script_bundle(root: Path, name: str, source: str, attachments, *, cancel_event=None) -> Path:
    """Publie le point d’entrée après les annexes, sans écraser un dossier existant."""
    from .file_ops import write_text_file

    _check_cancelled(cancel_event)
    basename, _ = _script_name(name)
    filename = basename + ".fja"
    paths = {filename.casefold()}
    files = []
    for relative, content in attachments:
        path = PurePosixPath(relative)
        if not path.parts or path.is_absolute() or any(
                part.endswith((".", " ")) or _INVALID_NAME.search(part) or _reserved_name(part)
                for part in path.parts):
            raise ValueError(f"Chemin d’annexe invalide : {relative}")
        key = path.as_posix().casefold()
        if key in paths or path.parts[0].casefold() == filename.casefold():
            raise ValueError(f"Chemin d’annexe déjà utilisé : {relative}")
        paths.add(key)
        files.append((path, content))

    library = Path(root).expanduser().resolve()
    library.mkdir(parents=True, exist_ok=True)
    directory = library / basename
    with TemporaryDirectory(prefix=".fauja-scenario-", dir=library) as staging:
        # Stage a complete child and publish it as one directory rename. The library
        # watcher then sees the entry and its annexes together.
        draft = Path(staging) / basename
        draft.mkdir()
        for path, content in files:
            target = draft.joinpath(*path.parts)
            target.parent.mkdir(parents=True, exist_ok=True)
            write_text_file(str(target), content, check_cancelled=lambda: _check_cancelled(cancel_event))
        text = source if source.endswith("\n") else source + "\n"
        write_text_file(filename, text, base_dir=draft, check_cancelled=lambda: _check_cancelled(cancel_event))
        _check_cancelled(cancel_event)
        if directory.exists() or directory.is_symlink():
            raise ValueError(f"destination existe déjà : {directory}")
        try:
            draft.rename(directory)
        except FileExistsError as error:
            raise ValueError(f"destination existe déjà : {directory}") from error
    return directory / filename


class ScriptLibrary:
    def __init__(self, paths=(), *, root: Path | None = None):
        self.root = Path(root) if root is not None else None
        self._absolute_prefix = (self.root.absolute().as_posix().rstrip("/").casefold() + "/"
                                 if self.root is not None else "")
        rows = [(path, self._relative_label(path)) for path in paths]
        rows.sort(key=lambda row: (row[0].name.casefold(), row[1].casefold(), row[0].name))
        self.paths = tuple(path for path, _ in rows)
        self._labels = dict(rows)
        self._names = tuple((path, _search_key(label)) for path, label in rows)
        self._by_label = defaultdict(list)
        self._by_filename = defaultdict(list)
        for path, label in rows:
            self._by_label[label.casefold()].append(path)
            for name in {path.name.casefold(), path.stem.casefold()}:
                self._by_filename[name].append(path)

    def label(self, path: Path) -> str:
        label = self._labels.get(path)
        return label if label is not None else self._relative_label(path)

    def _relative_label(self, path: Path) -> str:
        return path.relative_to(self.root).as_posix() if self.root is not None else path.name

    @classmethod
    def scan(cls, root):
        try:
            with scandir(root) as entries:
                paths = []
                for entry in entries:
                    if entry.name.casefold().endswith(".fja") and entry.is_file():
                        paths.append(Path(entry.path))
                    elif entry.is_dir(follow_symlinks=False):
                        script = Path(entry.path) / (entry.name + ".fja")
                        if script.is_file():
                            paths.append(script)
                return cls(paths, root=Path(root))
        except (FileNotFoundError, NotADirectoryError):
            return cls()

    def matching(self, query):
        terms = _search_key(query).split()
        if not terms:
            return self.paths
        return tuple(path for path, label in self._names if all(term in label for term in terms))

    def exact(self, query, matches):
        """Resolve an indexed path, or a unique name in the current selection."""
        key = query.casefold()
        if self._absolute_prefix and key.startswith(self._absolute_prefix):
            paths = self._by_label.get(key.removeprefix(self._absolute_prefix), ())
            return paths[0] if len(paths) == 1 else None
        if key.startswith("/"):
            return None
        for index in (self._by_label, self._by_filename):
            candidates = index.get(key, ())
            if matches is not self.paths:
                candidates = [path for path in candidates if path in matches]
            if len(candidates) == 1:
                return candidates[0]
        return None
