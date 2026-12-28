# SPDX-License-Identifier: MPL-2.0
"""Create a reproducible FAUJA Community source ZIP from an explicit selection.

No Git operations, SDK binaries, model downloads or private repository history.
Review the selected sources and rights before distributing any resulting ZIP.
"""
import argparse
from hashlib import sha256
from pathlib import Path
import re
import tempfile
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
MPL_SHA256 = "fab3dd6bdab226f1c08630b1dd917e11fcb4ec5e1e020e2c16f83a0a13863e85"
MANIFEST = "community/modules.txt"
FIXED_FILES = (
    ".gitattributes", ".gitignore", ".github/ISSUE_TEMPLATE/bug_report.yml",
    ".github/ISSUE_TEMPLATE/improvement.yml", ".github/ISSUE_TEMPLATE/translation.yml",
    ".github/PULL_REQUEST_TEMPLATE.md",
    ".github/workflows/community.yml", "README.md", "README.fr.md", "CHANGELOG.md",
    "README.es.md", "README.ja.md", "README.nl.md", "README.sv.md",
    "tools/prepare_qt_sources.py", "tools/build_regex_native.py",
    "native/regex_native.cpp", "tests/test_regex_native.py",
    *(f"docs/screenshots/{lang}-{screen}.png" for lang in ("fr", "en", "es", "ja", "nl", "sv")
      for screen in ("ide", "photo", "setup")),
    "CONTRIBUTING.md", "SECURITY.md", "CODE_OF_CONDUCT.md", "LICENSE",
    "community/RUNTIME-LICENSE.txt", "community/legal/NOTICES.txt", "community/legal/qt-sources.json",
    "community/legal/LGPL-3.0-only.txt", "community/legal/GPL-3.0-only.txt",
    "community/desktop.txt", "docs/manuels/video/CREDITS.txt",
    "docs/manuels/video/Photos/Alpes.png", "docs/manuels/video/Photos/Canyon.png",
    "docs/manuels/video/Photos/Hopper.jpg",
    "docs/manuels/video/Modux-3D-EN.mp4", "docs/manuels/video/Modux-3D-FR.mp4",
    "docs/manuels/video/Modux-3D-EN.vtt", "docs/manuels/video/Modux-3D-FR.vtt",
    "community/LICENSE", "community/README.md", "community/__main__.py", MANIFEST,
    "community/demo.fja", "community/launcher.cs", "community/setup.cs", "examples/bonjour.fja",
    "examples/modules/FRAMES/module.toml", "examples/modules/FRAMES/main.py",
    "theme.py", "src/fauja/community_ide.py", "src/fauja/community_install.py",
    "src/fauja/community_console.py", "tools/build_community.py", "tools/build_windows_community.py",
    "tools/export_community.py", "tools/check_translations.py", "tests/test_translations.py", "tests/test_community.py", "tests/test_community_desktop.py",
    "tests/test_community_extensions.py", "tests/test_module_texts.py",
    "tests/test_module_editor.py", "tests/test_multilingual.py", "tests/test_community_export.py",
    "docs/REFERENCE_EN.md", "docs/REFERENCE_FR.md",
    "docs/manuels/FAUJA-EN.pdf", "docs/manuels/FAUJA-FR.pdf",
    "docs/manuels/Start-EN.pdf", "docs/manuels/Demarrer-FR.pdf",
    "docs/manuels/FAUJA-EN.tex", "docs/manuels/FAUJA-FR.tex",
    "docs/manuels/Start-EN.tex", "docs/manuels/Demarrer-FR.tex",
    "docs/manuels/guide-EN.tex", "docs/manuels/guide-FR.tex",
    "docs/manuels/layout.tex", "docs/manuels/welcome.tex", "docs/manuels/glossary.tsv",
    "docs/manuels/build.py",
)


def _check_path(path):
    for part in (*reversed(path.parents), path):
        if part.name.casefold() in {"..", ".git"} or part.is_symlink() or part.is_junction():
            raise ValueError(f"Unsafe path component: {part.name}")


def _read(root, name):
    path = root / name
    _check_path(path)
    info = path.stat()
    if not path.is_file() or info.st_nlink != 1 or path.resolve(strict=True) != path:
        raise ValueError(f"Expected a single regular file: {name}")
    return path.read_bytes()


def _selection(manifest):
    names = manifest.decode("utf-8").splitlines()
    if not names or names != sorted(set(names)):
        raise ValueError("Expected a nonempty, sorted, unique module list")
    for name in names:
        if not re.fullmatch(r"(?:FaujaLang|fauja)/[A-Za-z_][A-Za-z_0-9]*\.py", name):
            raise ValueError(f"Invalid source path: {name!r}")
        stem = Path(name).stem.casefold()
        if stem.startswith("modux") or re.fullmatch(r"con|prn|aux|nul|(?:com|lpt)[1-9]", stem):
            raise ValueError(f"Reserved or excluded module: {name}")
    selected = set(FIXED_FILES).union(f"src/{name}" for name in names)
    if len({name.casefold() for name in selected}) != len(selected):
        raise ValueError("Case-insensitive path collision")
    return sorted(selected)


def _content(name, data):
    if name.endswith((".pdf", ".mp4", ".jpg", ".png")):
        return data
    data = data.replace(b"\r\n", b"\n")
    if name == "community/LICENSE" and sha256(data).hexdigest() != MPL_SHA256:
        raise ValueError("Expected the official Mozilla Public License 2.0 text")
    text = data.decode("utf-8-sig")
    # A clock pattern such as \d\d:\d\d also contains a drive-like sequence.
    if "\0" in text or re.search(
        r"(?i)(?<!\\d\\)\b[A-Z]:[\\/](?!(?:Test|Photos|projet|models|venvs|Images|Utilisateurs)[\\/])[\w .-]+[\\/]|"
        r"\w+://[^\s/@:]+:[^\s/@]+@|-----BEGIN [A-Z ]*PRIVATE KEY-----|"
        r"\b(?:ghp_|github_pat_|sk-)[A-Za-z0-9_-]{20,}", text
    ):
        raise ValueError(f"Review potentially private content: {name}")
    if not name.endswith((".py", ".cs")):
        return data
    prefix = "//" if name.endswith(".cs") else "#"
    notice = f"{prefix} SPDX-License-Identifier: MPL-2.0"
    lines = text.splitlines(keepends=True)
    for line in lines:
        if line.startswith(("# SPDX-License-Identifier:", "// SPDX-License-Identifier:")):
            if line.strip() != notice:
                raise ValueError(f"Conflicting license notice: {name}")
    if not any(line.strip() == notice for line in lines):
        index = int(text.startswith("#!"))
        for pos, line in enumerate(lines[:2]):
            if re.match(r"^\s*#.*?coding[:=]\s*[-\w.]+", line):
                index = pos + 1
        lines.insert(index, notice + "\n")
    encoding = "utf-8-sig" if data.startswith(b"\xef\xbb\xbf") else "utf-8"
    return "".join(lines).encode(encoding)


def export(output, *, root=ROOT):
    """Write a ZIP atomically. Missing or unsafe sources abort the entire export."""
    root = Path(root).absolute()
    output = Path(output).absolute()
    if output.suffix.lower() != ".zip":
        raise ValueError("Expected a .zip destination")
    _check_path(output)
    manifest = _read(root, MANIFEST)
    selected = set(_selection(manifest))
    desktop = _read(root, "community/desktop.txt").decode("utf-8").splitlines()
    if not desktop or desktop != sorted(set(desktop)):
        raise ValueError("Invalid desktop manifest")
    for item in desktop:
        if (not re.fullmatch(r"(?:IDE|FaujaLang|fauja(?:/ui_generated|/application(?:/handlers)?)?)/[A-Za-z_]\w*\.py", item)
                and not re.fullmatch(r"IDE/locales/(?:ide|help|setup)/[a-z]{2,3}(?:-[a-z0-9]{2,8})*\.json", item)):
            raise ValueError(item)
        if Path(item).stem.casefold().startswith("modux"):
            raise ValueError(item)
        selected.add("src/" + item)
    if len({s.casefold() for s in selected}) != len(selected):
        raise ValueError("Case-insensitive path collision")
    selected = sorted(selected)
    output.parent.mkdir(exist_ok=True, parents=True)
    # Create the file beside the destination so it inherits the output
    # directory's Windows ACL, even when a separate build account runs this.
    with tempfile.NamedTemporaryFile(dir=output.parent, delete=False) as handle:
        candidate = Path(handle.name)
    try:
        with ZipFile(candidate, "w") as archive:
            for name in selected:
                raw = manifest if name == MANIFEST else _read(root, name)
                entry = ZipInfo(name)
                entry.create_system = 3
                entry.external_attr = 0o100644 << 16
                archive.writestr(entry, _content(name, raw), compress_type=ZIP_DEFLATED)
        with ZipFile(candidate) as archive:
            if archive.namelist() != selected or archive.testzip() is not None:
                raise ValueError("ZIP verification failed")
        candidate.replace(output)
    finally:
        candidate.unlink(missing_ok=True)
    return len(selected)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "dist/FAUJA-Community-sources.zip")
    args = parser.parse_args()
    try:
        count = export(args.output)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(f"{count} files in {args.output}")
    print("SHA256", sha256(args.output.read_bytes()).hexdigest())
