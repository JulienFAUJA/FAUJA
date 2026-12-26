# SPDX-License-Identifier: MPL-2.0
"""Verify the Qt archives and assemble corresponding source and attribution files."""
import argparse
import hashlib
import json
from pathlib import Path
import posixpath
import re
import tarfile
from urllib.request import urlopen
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "community/legal/qt-sources.json"
NOTICE = re.compile(r"/(?:[^/]*licen[cs]e[^/]*|copyright[^/]*|copying[^/]*)$", re.I)


def notices(path):
    files = {}
    with tarfile.open(path, "r|xz") as archive:
        for item in archive:
            if (item.isfile() and item.size < 1_000_000
                    and (item.name.endswith("qt_attribution.json") or NOTICE.search(item.name))):
                files[item.name] = archive.extractfile(item).read().decode("utf-8-sig", "replace")
    for name, body in sorted(files.items()):
        if not name.endswith("qt_attribution.json"):
            continue
        yield from ("", name, body)
        try:
            rows = json.loads(body)
        except ValueError:
            continue
        for row in rows if isinstance(rows, list) else [rows]:
            refs = row.get("LicenseFile", [])
            for ref in refs if isinstance(refs, list) else [refs]:
                data = files.get(posixpath.normpath(posixpath.join(posixpath.dirname(name), ref)))
                if data:
                    yield data
    yield from dict.fromkeys(data for name, data in files.items() if "/LICENSES/" in name)


def prepare(out):
    cache = out / "qt"
    cache.mkdir(parents=True, exist_ok=True)
    lines = ["Qt 6.12.0 and Qt for Python — attribution files from the corresponding source distributions.",
             "This inventory includes optional components that may not be present in this build."]
    sources = []
    for name, info in json.loads(MANIFEST.read_text("utf-8")).items():
        if not re.fullmatch(r"[\w.-]+\.tar\.xz", name) or not info["url"].startswith("https://download.qt.io/"):
            raise ValueError(name)
        path = cache / name
        if path.exists():
            data = path.read_bytes()
        else:
            with urlopen(info["url"], timeout=180) as response:
                data = response.read()
        if hashlib.sha256(data).hexdigest() != info["sha256"]:
            raise ValueError(f"SHA256 mismatch for {name}")
        if not path.exists():
            path.write_bytes(data)
        sources.append(path)
        lines.extend(notices(path))
    with ZipFile(out / "FAUJA-Qt-Sources-6.12.0.zip", "w") as archive:
        archive.write(MANIFEST, MANIFEST.name)
        for path in sources:
            archive.write(path, path.name)
    (out / "qt-attributions.txt").write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / "dist/FAUJA-Community-Windows")
    prepare(parser.parse_args().out)
