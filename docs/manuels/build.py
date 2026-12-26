# SPDX-License-Identifier: MPL-2.0
"""Build the FAUJA welcome guides and appendices from RedacLivre styles and the FAUJA reference.

From the repository root run python docs/manuels/build.py
Use --styles PATH for another RedacLivre/bookforge/styles checkout.
Requires Python 3.12+, LuaLaTeX, BookForge and its standard TeX dependencies.
Intermediate files stay in a temporary directory. No network access is required.
"""
from argparse import ArgumentParser
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
GLOSSARY = dict(line.split("\t") for line in (HERE / "glossary.tsv").read_text("utf-8").splitlines())
MARKER = chr(96)
SPECIAL = {
    "\\": r"\textbackslash{}", "<": r"\textless{}", ">": r"\textgreater{}",
    "→": r"\ensuremath{\rightarrow}", "^": r"\textasciicircum{}", "~": r"\textasciitilde{}",
    "≤": r"\ensuremath{\leq}", "≥": r"\ensuremath{\geq}",
    **{c: "\\" + c for c in "{}$#%_&"},
}


def escape(text):
    return "".join(SPECIAL.get(c, c) for c in text)


def prose(text):
    pieces = text.replace(" ; ", ". ").split(MARKER)
    return "".join(r"\texttt{" + escape(p).replace(r"\_", r"\_\allowbreak{}") + "}"
                   if i % 2 else escape(p) for i, p in enumerate(pieces))


def field_line(row, fr):
    path, syntax, kind, parent, *extra = row[2:].split(" — ")
    if not fr and "[FR] " in extra[-1]:
        extra[-1] = GLOSSARY[extra[-1].removeprefix("[FR] ")]
    elif not fr:
        extra = [GLOSSARY[x[5:]] if x.startswith("[FR] ") else x for x in extra]
    choices = parent.partition(" (")[2].removesuffix(")")
    if choices:
        extra.insert(0, choices)
    if kind in {"type non précisé par le catalogue", "type not specified by catalog"}:
        kind = "libre selon le contexte" if fr else "context-dependent"
    if kind in {"non accepté dans ce contexte", "not accepted in this context"}:
        kind = r"\textcolor{bfImportantFrame}{" + escape(kind) + "}"
        extra = extra[-1:]
    else:
        kind = escape(kind)
    name = escape(path.replace(MARKER, "")).replace(".", r"\allowbreak{}.")
    return rf"\FieldRow{{{name}}}{{{kind}}}{{{prose(' · '.join(extra))}}}"


def entry(title, body, fr):
    verb, status = title.split(" · ")
    if fr:
        status = {"experimental": "expérimental", "deprecated": "obsolète"}.get(status, status)
    before, _, after = body.partition(MARKER * 3)
    _, _, after = after.partition(MARKER * 3)  # field rows below replace the verbose syntax tree
    rows = [r"\VerbTitle{" + escape(verb) + "}{" + status + "}"]
    paragraphs = before.split("\n\n")
    rows += [prose(p.strip()) + r"\par" for p in paragraphs if p.strip() and not p.startswith("###")]
    count = 0
    code = False
    for line in after.splitlines():
        if line.startswith(MARKER * 3):
            rows.append(r"\end{extraitcode}" if code else r"\begin{extraitcode}{Fauja}")
            code = not code
        elif code:
            rows.append(line.rstrip())
        elif line.startswith("- " + MARKER + ".") and " — Syntax" in line:
            rows.append(field_line(line, fr))
            count += 1
        elif line.startswith("### ") or line in {"Fields", "Attributs"}:
            rows.append(r"\SmallTitle{" + prose(line.removeprefix("### ")) + "}")
        elif line:
            rows.append(prose(line) + r"\par")
    assert not code
    return "\n".join(rows), count


def write_reference(language, version):
    fr = language == "FR"
    source = (HERE.parent / f"REFERENCE_{language}.md").read_text("utf-8")
    blocks = [b.partition("\n\n") for b in source.split("\n## ") if " · " in b.splitlines()[0] and not b.startswith("#")]
    cards = []
    fields = 0
    for heading, _, body in sorted(blocks):
        part, count = entry(heading, body, fr)
        cards.append(part)
        fields += count
    expected = re.search(r"(?:Coverage|Couverture) *: (\d+) [^;]+; (\d+)", source)
    assert (len(cards), fields) == tuple(map(int, expected.groups()))
    content = "\n".join(cards)
    assert "[FR]" not in content
    if not version:
        package = (ROOT / "src/fauja/__init__.py").read_text("utf-8")
        version = re.search(r'^__version__ = "(.*)"', package, re.M)[1]
    if not re.fullmatch(r"v\d+\.\d+\.\d+b\d+", version):
        raise ValueError("Invalid manual version")
    header = rf"\def\VersionFAUJA{{{version}}}\def\VerbCount{{{len(cards)}}}\def\PathCount{{{fields}}}"
    (OUT / f"index-{language}.tex").write_text(header, "utf-8")
    (OUT / f"catalog-{language}.tex").write_text(content, "utf-8")
    print(language, version, len(cards), "verbs,", fields, "fields", flush=True)


def build(language, styles, passes, version, target):
    OUT.mkdir(exist_ok=True, parents=True)
    write_reference(language, version)
    if target in {"all", "welcome"}:
        compile_tex("Demarrer-FR" if language == "FR" else "Start-EN", styles, passes)
    if target in {"all", "reference"}:
        compile_tex("FAUJA-" + language, styles, passes)


def compile_tex(name, styles, passes):
    env = dict(os.environ)
    env["TEXINPUTS"] = os.pathsep.join([HERE.as_posix(), styles.as_posix(), env.get("TEXINPUTS", "")])
    for n in range(passes):
        print(name, "pass", n + 1, flush=True)
        args = ["lualatex", "-interaction=nonstopmode", "-halt-on-error", name + ".tex"]
        with (OUT / f"{name}.stdout").open("wb") as stream:
            result = subprocess.run(args, env=env, cwd=OUT, stdout=stream, stderr=subprocess.STDOUT)
        if result.returncode:
            print((OUT / f"{name}.stdout").read_text("utf-8", errors="replace")[-2000:], file=sys.stderr)
            result.check_returncode()
    if passes:
        log = (OUT / f"{name}.log").read_text("utf-8", errors="replace")
        for marker in ["Missing character:", "Overfull ", "undefined references", "Rerun to get"]:
            if marker in log:
                print(marker, log.count(marker), file=sys.stderr)
        shutil.copyfile(OUT / f"{name}.pdf", HERE / f"{name}.pdf")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--styles", type=Path, default=ROOT.parent / "RedacLivre/bookforge/styles")
    parser.add_argument("--passes", type=int, default=3)
    parser.add_argument("--language", choices=["FR", "EN"])
    parser.add_argument("--version", help="Override the version read from the FAUJA sources")
    parser.add_argument("--target", choices=["all", "welcome", "reference"], default="all")
    options = parser.parse_args()
    with TemporaryDirectory(prefix="bookforge-", dir=HERE) as directory:
        OUT = Path(directory)
        for lang in ([options.language] if options.language else ["FR", "EN"]):
            build(lang, options.styles.resolve(), options.passes, options.version, options.target)
