# SPDX-License-Identifier: MPL-2.0
"""Assemble the Windows x64 installer from installed distributions, never from other checkouts."""
from __future__ import annotations

import argparse
from hashlib import sha256
from importlib.metadata import PackageNotFoundError, distribution
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "dist" / "FAUJA-Community-Windows"
IDE_RUNTIME = "fauja-ide-runtime"
PRIVATE_PACKAGES = {"fhud", "fhud_theme", "softhub_sdk"}
CSC = Path(os.environ.get("WINDIR", "C:/Windows")) / "Microsoft.NET/Framework64/v4.0.30319/csc.exe"
PACKS = {
    "MEDIAPIPE_POSE": "mediapipe absl-py certifi flatbuffers sounddevice cffi pycparser matplotlib "
                      "contourpy cycler fonttools kiwisolver packaging pyparsing python-dateutil",
    "VISION": "numpy opencv-contrib-python",
}
QT = {"Qt6Multimedia.dll", "Qt6MultimediaWidgets.dll", "QtMultimedia.pyd", "QtMultimediaWidgets.pyd",
      "Qt6OpenGL.dll", "Qt6OpenGLWidgets.dll", "Qt6SpatialAudio.dll",
      "plugins/multimedia/windowsmediaplugin.dll", "QtCore.pyd", "QtGui.pyd", "QtWidgets.pyd", "QtSvg.pyd", "QtNetwork.pyd",
      "Qt6Core.dll", "Qt6Gui.dll", "Qt6Widgets.dll", "Qt6Svg.dll", "Qt6Network.dll",
      "__init__.py", "_config.py", "_git_pyside_version.py", "pyside6.abi3.dll",
      "platforms/qwindows.dll", "platforms/qoffscreen.dll", "styles/qmodernwindowsstyle.dll",
      "imageformats/qjpeg.dll", "imageformats/qico.dll", "imageformats/qsvg.dll",
      "plugins/platforms/qwindows.dll", "plugins/platforms/qoffscreen.dll",
      "plugins/styles/qmodernwindowsstyle.dll", "plugins/imageformats/qjpeg.dll",
      "plugins/imageformats/qico.dll", "plugins/imageformats/qsvg.dll"}


def check_release_files(names):
    for name in names:
        lower = name.lower().replace("\\", "/")
        if ("nudenet/" in lower or lower.endswith(".onnx") or "ffmpeg" in lower
                or re.search(r"/(?:avcodec|avformat|avutil|swresample|swscale)-\d+\.dll$", lower)):
            raise ValueError(f"Excluded from the Community installer: {name}")


def native_component(path):
    if path.parts[0] not in PRIVATE_PACKAGES:
        return False
    if re.fullmatch(r"[a-zA-Z_]\w*\.cp\d+-win_amd64\.pyd", path.name):
        return True
    return (path.parts[1:-1] == ("theme_assets",)
            and (path.name in {"Orbitron-Light.ttf", "Orbitron-OFL.txt"} or path.suffix == ".svg"))


def check_ide_runtime(names):
    """Reject missing native libraries and older caches with readable SDK code."""
    roots = set()
    for name in names:
        path = Path(name.replace("\\", "/"))
        if tuple(part.lower() for part in path.parts[:2]) != ("runtime", "packages") or len(path.parts) < 3:
            continue
        if path.parts[2].lower() not in PRIVATE_PACKAGES:
            continue
        module = Path(*path.parts[2:])
        if ".." in module.parts or not native_component(module):
            raise ValueError(f"Unexpected private runtime file: {name}")
        if len(module.parts) == 2 and module.name.startswith("__init__."):
            roots.add(module.parts[0])
    if roots != PRIVATE_PACKAGES:
        raise ValueError("Rebuild runtime.zip with the separate compiled FAUJA IDE runtime")


def selected(name, path):
    if "ffmpeg" in path.name.lower():
        return False
    if "asio" in path.name.lower() and path.suffix == ".dll":
        return False
    if name in {"fhud-sdk", "softhub-sdk"}:
        return False
    if any(s in {"..", "__pycache__", "tests", "test", "examples", "sample_data"} for s in path.parts):
        return False
    if path.suffix in {".pyc", ".pyo", ".pth", ".exe", ".lib", ".h", ".pyi"}:
        return False
    if path.parts[0].endswith(".dist-info"):
        return path.name in {"METADATA", "WHEEL"} or "license" in str(path).lower()
    rel = "/".join(path.parts[1:])
    if name in {"PySide6-Essentials", "PySide6-Addons"}:
        return rel in QT or rel.startswith(("msvcp", "vcruntime", "concrt", "support/"))
    if name == IDE_RUNTIME:
        return native_component(path)
    return True


def packages(archive, names, prefix=""):
    versions = {}
    seen = set()
    for name in names.split():
        package = distribution(name)
        versions[name] = package.version
        for path in package.files:
            if not selected(name, path):
                continue
            origin = package.locate_file(path)
            dest = prefix + path.as_posix()
            if dest not in seen and origin.is_file() and not origin.is_symlink():
                archive.write(origin, dest)
                seen.add(dest)
    archive.writestr(prefix + "versions.json", json.dumps(versions, indent=2))


def compile_launcher(source, output, *options):
    subprocess.run([CSC, "/nologo", "/target:winexe", "/platform:x64", "/optimize+",
                    "/out:" + str(output), *options, ROOT / "community" / source],
                   check=True)


def runtime(archive):
    base = Path(sys.base_prefix)
    tag = f"python{sys.version_info.major}{sys.version_info.minor}"
    for source in ("python.exe", "pythonw.exe", "python3.dll", tag + ".dll",
                   "vcruntime140.dll", "vcruntime140_1.dll", "LICENSE.txt"):
        archive.write(base / source, "runtime/" + source)
    for folder in ("DLLs", "Lib"):
        for here, dirs, names in os.walk(base / folder):
            dirs[:] = [f for f in dirs if f not in {"__pycache__", "site-packages", "test", "tests",
                                                   "idlelib", "tkinter", "ensurepip", "turtledemo", "venv"}]
            for name in names:
                if name.endswith((".py", ".pyd", ".dll", ".pem", ".txt")) and not name.startswith("_test"):
                    file = Path(here) / name
                    archive.write(file, "runtime/" + file.relative_to(base).as_posix())
    archive.writestr("runtime/" + tag + "._pth", ".\nDLLs\nLib\npackages\n../src\n")
    packages(archive, f"PySide6-Essentials PySide6-Addons shiboken6 pillow tomlkit {IDE_RUNTIME}", "runtime/packages/")
    check_ide_runtime(archive.namelist())


def inventory(path):
    with path.open("rb") as stream:
        digest = sha256()
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    with ZipFile(path) as archive:
        size = sum(row.file_size for row in archive.infolist())
    return dict(file=path.name, bytes=path.stat().st_size, installed=size, sha256=digest.hexdigest())


def make_packs(model, out):
    sys.path.insert(0, str(ROOT / "src"))
    from FaujaLang.vision import MODEL, MODEL_SHA256
    if not model or sha256(model.read_bytes()).hexdigest() != MODEL_SHA256:
        raise ValueError("Provide the approved Pose Landmarker Full model using --model")
    for identity, names in PACKS.items():
        path = out / (identity + ".zip")
        with ZipFile(path, "w", ZIP_DEFLATED, compresslevel=2) as pack:
            packages(pack, names)
            if identity == "MEDIAPIPE_POSE":
                pack.write(model, MODEL)
        print(identity, inventory(path), flush=True)


def add_native_regex(archive):
    """Include optional local native binaries and notices, or leave Python fallback."""
    native_dir = ROOT / "src/FaujaLang/_regex_native_bin"
    if not native_dir.is_dir():
        return False
    names = ("fauja_regex.dll", "libpcre2-8-0.dll",
             "PCRE2-LICENCE.txt", "PCRE2-COPYING.txt")
    for name in names:
        path = native_dir / name
        if not path.is_file() or path.is_symlink() or path.resolve(strict=True) != path.absolute():
            raise ValueError(f"Incomplete or unsafe optional regex package: {name}")
        archive.write(path, "src/FaujaLang/_regex_native_bin/" + name)
    archive.write(ROOT / "native/regex_native.cpp", "licenses/source/native/regex_native.cpp")
    archive.write(ROOT / "tools/build_regex_native.py", "licenses/source/tools/build_regex_native.py")
    return True


def assemble(out, base_url):
    with ZipFile(out / "runtime.zip") as base:
        check_ide_runtime(base.namelist())
        check_release_files(base.namelist())
        if not any(
                name.endswith("/licenses/RUNTIME.txt") and base.read(name).replace(b"\r\n", b"\n")
                == (ROOT / "community/RUNTIME-LICENSE.txt").read_text("utf-8").encode("utf-8")
                for name in base.namelist()):
            raise ValueError("Missing or outdated compiled runtime license")
    for key in PACKS:
        with ZipFile(out / (key + ".zip")) as pack:
            check_release_files(pack.namelist())
    with tempfile.TemporaryDirectory(dir=out) as work:
        temp = Path(work)
        launch = temp / "FAUJA.exe"
        version = re.search(r'__version__ = "(v[0-9.]+b[0-9]+)"',
                            (ROOT / "src/fauja/__init__.py").read_text("utf-8"))[1]
        metadata = temp / "version.cs"
        metadata.write_text(
            'using System.Reflection;\n[assembly: AssemblyProduct("FAUJA Community Edition")]\n'
            f'[assembly: AssemblyInformationalVersion("{version}")]\n'
            f'[assembly: AssemblyFileVersion("{version[1:].replace("b", ".")}")]\n', "utf-8")
        compile_launcher("launcher.cs", launch, str(metadata.resolve()))
        payload = out / "FAUJA.zip"
        data = {key: inventory(out / (key + ".zip")) for key in PACKS}
        manifest = dict(packages=data, url=base_url)
        with ZipFile(payload, "w", ZIP_DEFLATED, compresslevel=3) as app:
            with ZipFile(out / "runtime.zip") as base:
                for entry in base.infolist():
                    app.writestr(entry.filename, base.read(entry))
            app.write(launch, "FAUJA.exe")
            modules = (ROOT / "community/modules.txt").read_text("utf-8").splitlines()
            desktop = (ROOT / "community/desktop.txt").read_text("utf-8").splitlines()
            for item in modules + desktop:
                if (not re.fullmatch(r"(?:FaujaLang|IDE|fauja(?:/ui_generated|/application(?:/handlers)?)?)/[A-Za-z_]\w*\.py", item)
                        and not re.fullmatch(r"IDE/locales/(?:ide|help|setup)/[a-z]{2,3}(?:-[a-z0-9]{2,8})*\.json", item)):
                    raise ValueError(item)
                if Path(item).stem.lower().startswith("modux"):
                    raise ValueError(item)
                app.write(ROOT / "src" / item, "src/" + item)
            add_native_regex(app)
            for name in ("examples/bonjour.fja", "examples/modules/FRAMES/module.toml",
                         "examples/modules/FRAMES/main.py"):
                app.write(ROOT / name, name)
            for locale in ("FR", "EN"):
                name = "Modux-3D-" + locale + ".mp4"
                app.write(ROOT / "docs/manuels/video" / name, "guides/" + name)
            app.write(ROOT / "docs/manuels/video/CREDITS.txt", "guides/CREDITS.txt")
            for photo in ("Hopper.jpg", "Alpes.png", "Canyon.png"):
                app.write(ROOT / "docs/manuels/video/Photos" / photo, "Photos/" + photo)
            app.writestr("packages.json", json.dumps(manifest, indent=2))
            app.write(ROOT / "theme.py", "theme.py")
            app.write(ROOT / "community/LICENSE", "LICENSE")
            for name in ("RUNTIME-LICENSE.txt", "legal/LGPL-3.0-only.txt", "legal/GPL-3.0-only.txt",
                         "legal/qt-sources.json"):
                app.write(ROOT / "community" / name, "licenses/" + Path(name).name)
            app.write(out / "qt-attributions.txt", "licenses/qt-attributions.txt")
            app.write(ROOT / "LICENSE", "licenses/FAUJA-scope.txt")
            for name in ("setup.cs", "launcher.cs"):
                app.write(ROOT / "community" / name, "licenses/source/community/" + name)
            app.write(ROOT / "tools/build_windows_community.py", "licenses/source/tools/build_windows_community.py")
            notices = (ROOT / "community/legal/NOTICES.txt").read_text("utf-8")
            notices += "\n\n" + (ROOT / "community/RUNTIME-LICENSE.txt").read_text("utf-8")
            notices += "\n\n" + (ROOT / "community/legal/qt-sources.json").read_text("utf-8")
            app.writestr("licenses/NOTICES.txt", notices.encode("utf-8-sig"))
            for name in ("Demarrer-FR.pdf", "Start-EN.pdf"):
                app.write(ROOT / "docs/manuels" / name, "guides/" + name)
        meta = inventory(payload)
        setup = (ROOT / "community/setup.cs").read_text("utf-8")
        generated = temp / "setup.cs"
        generated.write_text(setup.replace("__PAYLOAD_SHA256__", meta["sha256"]).replace(
            "__BASE_URL__", base_url), "utf-8-sig")
        compile_launcher(generated, out / "Installer-FAUJA.exe", str(metadata.resolve()), "/r:System.IO.Compression.dll",
                         "/r:System.IO.Compression.FileSystem.dll")
        # A local, single-file setup is useful before a download server exists.
        standalone = out / "offline" / "Installer-FAUJA.exe"
        standalone.parent.mkdir(exist_ok=True)
        compile_launcher(generated, standalone, str(metadata.resolve()), "/r:System.IO.Compression.dll",
                         "/r:System.IO.Compression.FileSystem.dll", "/resource:" + str(payload.resolve()) + ",FAUJA.zip")
        # A ZIP already lives inside the PE resources. Opening the executable with
        # ZipFile(..., "a") would rewrite its central directory and damage the PE.
        # ZIP writers seek back to update headers, so append-only mode is unsuitable.
        with standalone.open("r+b") as stream:
            stream.seek(0, os.SEEK_END)
            with ZipFile(stream, "w") as app:
                for name in PACKS:
                    app.write(out / (name + ".zip"), name + ".zip")
        with ZipFile(standalone) as check:
            if set(check.namelist()) != {name + ".zip" for name in PACKS} or check.testzip():
                raise ValueError("Invalid installer data packs")
        print("FAUJA", meta, standalone)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=OUT)
    parser.add_argument("--model", type=Path)
    parser.add_argument("--base-url", default="")
    parser.add_argument("--step", choices=("all", "runtime", "packs", "assemble"), default="all")
    args = parser.parse_args()
    if args.base_url and (not args.base_url.startswith("https://") or
                          any(ch in args.base_url for ch in '"\\\r\n?#')):
        parser.error("Expected an HTTPS directory")
    args.out.mkdir(exist_ok=True, parents=True)
    if args.step in ("all", "runtime"):
        try:
            distribution(IDE_RUNTIME)
        except PackageNotFoundError:
            parser.error("Install the separate compiled FAUJA IDE runtime in a clean environment first")
        with tempfile.TemporaryDirectory(dir=args.out) as folder:
            candidate = Path(folder) / "runtime.zip"
            with ZipFile(candidate, "w", ZIP_DEFLATED, compresslevel=2) as archive:
                runtime(archive)
            candidate.replace(args.out / "runtime.zip")
        print("Runtime ready", flush=True)
    if args.step in ("all", "packs"):
        make_packs(args.model, args.out)
    if args.step in ("all", "assemble"):
        assemble(args.out, args.base_url.rstrip("/") + "/" if args.base_url else "")


if __name__ == "__main__":
    main()
