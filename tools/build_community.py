# SPDX-License-Identifier: MPL-2.0
"""Build a standalone Python archive from the reviewed source manifest."""
import argparse
from pathlib import Path
import re
from runpy import run_path
import tempfile
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED


ROOT = Path(__file__).resolve().parents[1]


def sources():
    yield "__main__.py", ROOT / "community/__main__.py"
    base = ROOT / "src"
    names = (ROOT / "community/modules.txt").read_text("utf-8").splitlines()
    if names != sorted(set(names)):
        raise ValueError("The module list must be sorted and unique")
    for name in names:
        if not re.fullmatch(r"(?:FaujaLang|fauja)/[A-Za-z_]\w*\.py", name):
            raise ValueError(f"Invalid source name: {name}")
        source = base / name
        if source.resolve(strict=True) != source.absolute():
            raise ValueError(f"Unexpected link: {name}")
        yield name, source


def build(output):
    if output.suffix != ".pyz":
        raise ValueError("Expected a .pyz destination")
    # Use the same notices in a developer checkout and in an exported ZIP.
    # The isolated launcher (-I -S) does not put tools/ on sys.path.
    content = run_path(str(ROOT / "tools/export_community.py"))["_content"]
    license_text = content("community/LICENSE", (ROOT / "community/LICENSE").read_bytes())
    output.parent.mkdir(parents=True, exist_ok=True)
    # Create the file beside the destination so it inherits the output
    # directory's Windows ACL, even when a separate build account runs this.
    with tempfile.NamedTemporaryFile(dir=output.parent, delete=False) as handle:
        candidate = Path(handle.name)
    try:
        with ZipFile(candidate, "w") as archive:
            archive.writestr(ZipInfo("LICENSE"), license_text, compress_type=ZIP_DEFLATED)
            for name, source in sources():
                code = content(name, source.read_bytes())
                compile(code, name, "exec")
                entry = ZipInfo(name)
                entry.create_system = 3
                entry.external_attr = 0o100644 << 16
                archive.writestr(entry, code, compress_type=ZIP_DEFLATED)
        candidate.replace(output)
    finally:
        candidate.unlink(missing_ok=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "dist/FAUJA-Community.pyz")
    destination = parser.parse_args().output
    build(destination)
    print(destination)
