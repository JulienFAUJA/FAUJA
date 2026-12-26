# SPDX-License-Identifier: MPL-2.0
"""Black-box checks for the exact artifact, without the desktop environment."""
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import tomllib
import unittest
import zipfile


ROOT = Path(__file__).resolve().parents[1]


class CommunityTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(temp.cleanup)
        cls.directory = Path(temp.name)
        cls.archive = cls.directory / "FAUJA Community.pyz"
        cls.build()

    @classmethod
    def build(cls):
        subprocess.run([sys.executable, "-I", "-S", ROOT / "tools/build_community.py",
                        "--output", cls.archive], cwd=cls.directory, check=True, timeout=30)

    def invoke(self, *args, status=0):
        result = subprocess.run([sys.executable, "-I", "-S", "-X", "utf8", self.archive, *args],
                                cwd=self.directory, capture_output=True, encoding="utf-8", timeout=30)
        self.assertNotIn("Traceback", result.stderr)
        self.assertEqual(result.returncode, status, result.stderr)
        return result.stdout

    def test_artifact(self):
        first = self.archive.read_bytes()
        self.build()
        self.assertEqual(first, self.archive.read_bytes())
        with zipfile.ZipFile(self.archive) as z:
            files = (ROOT / "community/modules.txt").read_text(encoding="utf-8").splitlines()
            self.assertCountEqual(z.namelist(), ["LICENSE", "__main__.py", *files])
            self.assertEqual(z.read("LICENSE"), (ROOT / "community/LICENSE").read_bytes().replace(b"\r\n", b"\n"))
            for name in ["__main__.py", *files]:
                self.assertIn(b"# SPDX-License-Identifier: MPL-2.0", z.read(name), name)
        version = self.invoke("--version").strip()
        self.assertRegex(version, r"^v\d+\.\d+\.\d+b\d+$")
        self.assertIn(f'__version__ = "{version}"', (ROOT / "src/fauja/__init__.py").read_text("utf-8"))
        for doc in ("README.md", "README.fr.md", "CHANGELOG.md"):
            shown = re.search(r"v\d+\.\d+\.\d+b\d+", (ROOT / doc).read_text("utf-8"))
            self.assertIsNotNone(shown, doc)
            self.assertEqual(shown.group(), version, doc)
        desktop = ROOT / "pyproject.toml"
        if desktop.exists():
            project = tomllib.loads(desktop.read_text("utf-8"))["project"]
            contract = json.loads((ROOT / "softhub.contract.json").read_text("utf-8"))
            self.assertEqual(version[1:], project["version"])
            self.assertEqual(version, contract["software_version"])

    def test_language(self):
        source = ROOT / "examples/bonjour.fja"
        french = self.invoke("--translate", "FR", source)
        self.assertIn("MAJUSCULE:", french)
        target = self.directory / "été.fja"
        target.write_text(french, encoding="utf-8-sig")
        self.assertEqual(json.loads(self.invoke("--safe-run", target))["results"], ["BONJOUR, FAUJA !"])
        self.assertIn('MAJUSCULE TEXTE="été"', self.invoke("modux", "--translate", "FR", 'upper text="été"'))
        for language in ("FR", "EN"):
            expected = (ROOT / f"docs/REFERENCE_{language}.md").read_text("utf-8")
            self.assertEqual(self.invoke("--reference", language), expected)

    def test_multilingual_scripts_and_commands_without_desktop_packages(self):
        for code, verb, field in (("JA", "大文字", "テキスト"), ("ES", "MAYÚSCULAS", "TEXTO"),
                                  ("NL", "HOOFDLETTERS", "TEKST"), ("SV", "VERSALER", "TEXT")):
            with self.subTest(language=code):
                local = self.invoke("--translate", code, ROOT / "examples/bonjour.fja")
                self.assertIn(verb + ":", local)
                self.assertIn("." + field + ":", local)
                target = self.directory / f"script-{code}.fja"
                target.write_text(local, encoding="utf-8")
                self.assertEqual(json.loads(self.invoke("--safe-run", target))["results"], ["BONJOUR, FAUJA !"])
                self.assertIn(f'{verb} {field}="été"', self.invoke("modux", "--translate", code, 'upper text="été"'))

    def test_stable_examples(self):
        subprocess.run([sys.executable, "-I", "-S", Path(__file__).resolve(), "--catalog", self.archive],
                       cwd=self.directory, check=True, timeout=60)

    def test_simulation(self):
        demo = self.directory / "demo.fja"
        demo.write_bytes((ROOT / "community/demo.fja").read_bytes())
        existing = self.directory / "report.txt"
        existing.write_text("original")
        plan = json.loads(self.invoke("--simulate", demo, status=1))
        self.assertEqual([s["status"] for s in plan["steps"]], ["would_change", "blocked", "skipped"])
        self.assertFalse(plan["execution_started"])
        for command, code in [('write filepath="draft.txt" text="OK"', 0),
                              ('ecrire chemin_fichier="report.txt" texte="OK"', 1)]:
            result = json.loads(self.invoke("modux", "--simulate", command, status=code))
            self.assertEqual(result["blocked"], bool(code))
        self.invoke("--safe-run", demo, status=2)
        self.assertFalse((self.directory / "draft.txt").exists())
        self.assertEqual(existing.read_text(), "original")

    def test_unsupported(self):
        for args in [(), ("modux",)]:
            help_text = self.invoke(*args, "--language-help")
            self.assertIn("--simulate", help_text)
            for flag in ("--receipt", "--stream"):
                self.assertNotIn(flag, help_text)
                self.invoke(*args, flag, "x", status=2)
        self.invoke("--safe-run", "missing.fja", status=2)
        self.invoke("--translate", "DE", ROOT / "examples/bonjour.fja", status=2)
        self.invoke("modux", "--safe-run", "x", status=2)
        self.invoke("modux", "--simulate", "invalid_command", status=2)


def check_catalog(archive):
    """Run inside a fresh interpreter to avoid importing the desktop packages."""
    sys.path.insert(0, archive)
    from fauja.language_reference import EXAMPLES, examples
    from fauja.command_simulation import simulate_local_command
    from FaujaLang import Catalog, execute_restricted, simulate_script, translate_script
    from FaujaLang.operations import MOBILE_OPERATIONS

    case = unittest.TestCase()
    case.assertEqual({v.canonical for v in Catalog().verbs() if v.stability == "stable"}, EXAMPLES.keys())
    for language, target in (("FR", "EN"), ("EN", "FR")):
        for key in EXAMPLES:
            script, command = examples(key, language)
            translated = translate_script(script, target)
            plan = simulate_script(Path.cwd() / "catalog.fja", source_override=script)
            if command:
                preview = simulate_local_command(command)
                case.assertEqual([s["status"] for s in plan["steps"]],
                                 [s["status"] for s in preview["steps"]], key)
            if key in MOBILE_OPERATIONS | {"SUM", "AVG", "MIN", "MAX", "LEN", "CONCATENATE"}:
                case.assertEqual(execute_restricted(script)["results"],
                                 execute_restricted(translated)["results"], key)


if __name__ == "__main__":
    if sys.argv[1:2] == ["--catalog"]:
        check_catalog(sys.argv[2])
    else:
        unittest.main()
