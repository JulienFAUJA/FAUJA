# SPDX-License-Identifier: MPL-2.0
"""Verify the shipped files and user overlays without importing Qt."""
from __future__ import annotations

import json
from pathlib import Path
import runpy
from tempfile import TemporaryDirectory
import unittest
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from IDE.i18n import ROOT as LOCALES, Translations, read_file, verify_messages


class TranslationFilesTest(unittest.TestCase):
    def setUp(self):
        temporary = TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.home = Path(temporary.name)

    def test_shipped_files_and_manifest(self):
        check = runpy.run_path(str(ROOT / "tools/check_translations.py"))["check"]
        self.assertEqual(check(LOCALES), 0)
        manifest = (ROOT / "community/desktop.txt").read_text("utf-8").splitlines()
        for path in LOCALES.rglob("*.json"):
            self.assertIn(path.relative_to(ROOT / "src").as_posix(), manifest)

    def test_wrong_language_is_reported_even_when_keys_and_fields_match(self):
        checker = runpy.run_path(str(ROOT / "tools/check_translations.py"))["language_issues"]
        spanish = {"run": "Ejecutar", "file": "Abrir un archivo"}
        self.assertEqual({key for key, _ in checker("JA", spanish, {})}, {"run", "file"})
        self.assertEqual({key for key, _ in checker("NL", spanish, {"ES": spanish})}, {"file"})
        self.assertEqual({key for key, _ in checker("ES", {"run": "実行"}, {})}, {"run"})
        self.assertFalse(list(checker("SV", {"contact": "OK"}, {"EN": {"contact": "OK"}})))

    def test_interface_content_and_examples_stay_together(self):
        from IDE.i18n import default_messages
        t = Translations(self.home, "JA")
        for code in ("FR", "EN", "ES", "JA", "NL", "SV"):
            for old_preference in ("ES", "JA", "NL", "FR", "SV", "EN", "", "unknown"):
                t.select(code, old_preference)
                self.assertEqual(t.interface, code)
                self.assertEqual(t.preference, "")
                self.assertEqual(t("Exécuter"), default_messages("ide", code)["Exécuter"])
                self.assertEqual(t.setup("module.cancel"), default_messages("setup", code)["module.cancel"])
                self.assertEqual(t.help("syntax.guide"), default_messages("help", code)["syntax.guide"])
        self.assertFalse(t.folder.exists())

    def test_add_language_refresh_and_never_overwrite_an_edit(self):
        t = Translations(self.home, "SV")
        folder = t.prepare_folder()
        path = folder / "ide/fi.json"
        sample = {"name": "Suomi", "messages": {"Exécuter": "Suorita", "Ouvrir": "Avaa"}}
        path.write_text(json.dumps(sample, ensure_ascii=False), "utf-8-sig")
        t.reload()
        t.select("SV", "FI")
        self.assertEqual(t.interface, "FI")
        self.assertEqual(t("Exécuter"), "Suorita")
        self.assertEqual(t("Aide"), t.get("ide", "SV", "Aide"))
        self.assertTrue(any(i.file == path and i.reason == "missing" for i in t.issues))
        existing = folder / "ide/fr.json"
        changed = json.loads(existing.read_text("utf-8"))
        changed["messages"]["Ouvrir"] = "Charger"
        existing.write_text(json.dumps(changed), "utf-8")
        t.prepare_folder()
        t.reload()
        t.select("FR")
        self.assertEqual(t("Ouvrir"), "Charger")
        self.assertEqual(t("Exécuter"), "Exécuter")
        t.select("NL", "FR")
        self.assertEqual(t.interface, "NL")
        self.assertNotEqual(t("Ouvrir"), "Charger")

    def test_invalid_fields_are_not_formatted(self):
        data = {"A": "Hello {}", "B": "{count:.0f}", "C": "Hello"}
        invalid = {"A": "{0.__class__}", "B": "{count}", "C": " ", "D": "unknown"}
        valid, issues = verify_messages(self.home, invalid, data)
        self.assertEqual(valid, {})
        self.assertEqual({i.reason for i in issues}, {"invalid", "unused"})
        t = Translations(self.home, "ES")
        folder = t.prepare_folder()
        bad = folder / "ide/es.json"
        bad.write_text('{"name":"Español","messages":{"A":"a","A":"b"}}', "utf-8")
        with self.assertRaises(ValueError):
            read_file(bad)
        t.reload()
        t.select("ES")
        self.assertEqual(t("Exécuter"), "Ejecutar")
        self.assertTrue(any(i.file == bad and i.reason == "read" for i in t.issues))

    def test_empty_invalid_or_unknown_files_do_not_break_startup(self):
        t = Translations(self.home, "FR")
        folder = t.prepare_folder()
        for file in ("fr.json", "bad-code!.json", "zz.json"):
            (folder / "ide" / file).write_bytes(b"\xff")
        t = Translations(self.home, "FR")
        self.assertNotIn("ZZ", t.interfaces)
        self.assertEqual(t("Aide"), "Aide")
        self.assertEqual(len(t.issues), 3)


if __name__ == "__main__":
    unittest.main()
