# SPDX-License-Identifier: MPL-2.0
"""Exercise the source ZIP with a miniature, private-data-bearing checkout."""
from pathlib import Path
import runpy
import tempfile
import unittest
from unittest.mock import patch
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
EXPORT = runpy.run_path(str(ROOT / "tools/export_community.py"))
WINDOWS = runpy.run_path(str(ROOT / "tools/build_windows_community.py"))


class SourceExportTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.output = self.root / "preview.zip"
        for name in EXPORT["FIXED_FILES"]:
            self.write(name, "placeholder\n")
        self.write("community/desktop.txt", "fauja/community_ide.py\n")
        self.write("community/LICENSE", (ROOT / "community/LICENSE").read_text("utf-8"))
        self.write("community/modules.txt", "FaujaLang/extensions.py\nfauja/__init__.py\n")
        self.write("src/FaujaLang/extensions.py", "#!/usr/bin/env python\n# coding: utf-8\npass\n")
        self.write("src/fauja/__init__.py", '__version__ = "v1.0.0b1"\n')

    def write(self, name, body):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(body, encoding="utf-8", newline="\n")

    def export(self):
        EXPORT["export"](self.output, root=self.root)

    def test_only_selected_sources_get_notices_and_no_history_is_exported(self):
        private = [".git/config", ".env", "src/fauja/modux.py", "docs/rapports/internal.md",
                   "dist/FAUJA.exe", "third_party/SDK.dll", "docs/manuels/bookforge-temp/build.log"]
        for name in private:
            self.write(name, "private")
        self.export()
        first = self.output.read_bytes()
        self.export()
        self.assertEqual(self.output.read_bytes(), first)
        with ZipFile(self.output) as archive:
            names = archive.namelist()
            self.assertEqual(names, sorted(set(names)))
            self.assertFalse(set(names).intersection(private))
            self.assertIn("docs/manuels/Demarrer-FR.pdf", names)
            self.assertIn("docs/manuels/Start-EN.pdf", names)
            self.assertIn("src/fauja/community_ide.py", names)
            self.assertEqual(archive.read("README.md"), b"placeholder\n")
            self.assertEqual(archive.read("community/LICENSE"), (ROOT / "community/LICENSE").read_bytes().replace(b"\r\n", b"\n"))
            for name in names:
                if name.startswith("src/") and name.endswith(".py"):
                    self.assertIn(b"# SPDX-License-Identifier: MPL-2.0", archive.read(name))
                if name.startswith("docs/") and not name.endswith(".py"):
                    self.assertEqual(archive.read(name), b"placeholder\n")
            source = archive.read("src/FaujaLang/extensions.py")
            self.assertTrue(source.startswith(b"#!/usr/bin/env python\n# coding: utf-8\n# SPDX-"))
            self.assertNotIn(b"SPDX", (self.root / "src/FaujaLang/extensions.py").read_bytes())

    def test_public_sources_have_an_explicit_scope_and_keep_data_parseable(self):
        EXPORT["export"](self.output)
        with ZipFile(self.output) as archive:
            scope = archive.read("LICENSE").decode()
            self.assertIn("community/LICENSE", scope)
            self.assertIn("MPL-2.0", scope)
            for name in archive.namelist():
                if name.endswith((".py", ".cs")):
                    self.assertIn(b"SPDX-License-Identifier: MPL-2.0", archive.read(name), name)
                if name.endswith(".fja") or name.startswith("src/IDE/locales/"):
                    pattern = name.replace(Path(name).name, "*.json") if name.endswith(".json") else name
                    self.assertIn(pattern, scope)
                    self.assertEqual(archive.read(name), (ROOT / name).read_bytes().replace(b"\r\n", b"\n"))
                self.assertNotIn(name.split("/")[0], {"fhud", "fhud_theme", "softhub_sdk"})
                self.assertFalse(name.lower().endswith((".exe", ".dll", ".pyd", ".whl", ".onnx", ".task")), name)
            self.assertIn(b"endorsement", archive.read("docs/manuels/video/CREDITS.txt"))
            for code in ("fr", "en", "es", "ja", "nl", "sv"):
                readme = "README.md" if code == "en" else f"README.{code}.md"
                for screen in ("ide", "photo", "setup"):
                    path = f"docs/screenshots/{code}-{screen}.png"
                    self.assertIn(path.encode(), archive.read(readme))
                    self.assertTrue(archive.read(path).startswith(b"\x89PNG"))
                self.assertIn(b"community/RUNTIME-LICENSE.txt", archive.read(readme))
                self.assertIn(b"(LICENSE)", archive.read(readme))
                self.assertIn(b"tools/build_community.py", archive.read(readme))

    def test_manifest_validation_before_writing(self):
        for bad in ["../secret.py", "/etc/test.py", "FaujaLang/../a.py", "fauja/a.py:stream",
                    "fauja\\a.py", "fauja/modux.py", "fauja/A.py\nfauja/a.py", "fauja/CON.py",
                    "fauja/a.py\nfauja/a.py", "fauja/b.py\nfauja/a.py", ""]:
            with self.subTest(bad=bad):
                self.write("community/modules.txt", bad)
                with self.assertRaises(ValueError):
                    self.export()
                self.assertFalse(self.output.exists())

    def test_windows_build_rejects_cached_sdk_sources(self):
        check = WINDOWS["check_ide_runtime"]
        native = [f"runtime/packages/{pkg}/__init__.cp314-win_amd64.pyd"
                  for pkg in ("fhud", "fhud_theme", "softhub_sdk")]
        check(native + ["runtime/packages/fhud/theme_assets/Orbitron-OFL.txt",
                        "runtime/packages/tomlkit/__init__.py"])
        for forbidden in ("fhud/ui/factory.py", "fhud_theme/appearance.pyc",
                          "SoftHub_SDK/objects.PY", "fhud/core/storage.c",
                          "fhud/theme_assets/candidate_face_square.png"):
            with self.subTest(path=forbidden), self.assertRaises(ValueError):
                check(native + ["runtime/packages/" + forbidden])
        with self.assertRaises(ValueError):
            check(native[1:])

    def test_windows_package_selection_never_copies_sdk_sources(self):
        select = WINDOWS["selected"]
        for sdk, path in (("fhud-sdk", "fhud/ui/factory.py"),
                          ("softhub-sdk", "softhub_sdk/objects.py"),
                          ("fauja-ide-runtime", "fhud/__init__.py")):
            self.assertFalse(select(sdk, Path(path)))
        self.assertTrue(select("fauja-ide-runtime", Path("fhud/ui/factory.cp314-win_amd64.pyd")))

    def test_release_excludes_restricted_payloads_even_from_old_builds(self):
        self.assertEqual(set(WINDOWS["PACKS"]), {"VISION", "MEDIAPIPE_POSE"})
        for name in ("nudenet/320n.onnx", "cv2/opencv_videoio_ffmpeg500_64.dll",
                     "runtime/packages/PySide6/avcodec-62.dll", "nudenet/__init__.py"):
            with self.subTest(name=name), self.assertRaises(ValueError):
                WINDOWS["check_release_files"]([name])
        self.assertIn("community/RUNTIME-LICENSE.txt", EXPORT["FIXED_FILES"])

    def test_failed_checks_preserve_previous_zip(self):
        self.output.write_bytes(b"previous")
        self.write("community/LICENSE", "unexpected license")
        with self.assertRaises(ValueError):
            self.export()
        self.assertEqual(self.output.read_bytes(), b"previous")
        self.write("community/LICENSE", (ROOT / "community/LICENSE").read_text("utf-8"))
        self.write("src/FaujaLang/extensions.py", "# SPDX-License-Identifier: MIT\n")
        with self.assertRaises(ValueError):
            self.export()
        self.assertEqual(self.output.read_bytes(), b"previous")

    def test_links_and_missing_inputs_fail_closed(self):
        with patch.object(Path, "is_junction", lambda path: path.name == "src"):
            with self.assertRaises(ValueError):
                self.export()
        with patch.object(Path, "is_symlink", lambda path: path.name == "modules.txt"):
            with self.assertRaises(ValueError):
                self.export()
        (self.root / "src/fauja/community_ide.py").unlink()
        with self.assertRaises(FileNotFoundError):
            self.export()
        self.assertFalse(self.output.exists())

    def test_private_data_and_unsafe_output_are_rejected(self):
        self.write("README.md", "C:" + "/Users/" + "sample/test.jpg")
        with self.assertRaisesRegex(ValueError, "private"):
            self.export()
        self.assertFalse(self.output.exists())
        self.output = self.root / ".git" / "objects" / "archive.zip"
        with self.assertRaisesRegex(ValueError, "Unsafe"):
            self.export()
        self.assertFalse(self.output.exists())

    def test_clock_pattern_is_not_a_private_drive(self):
        pattern = rb"\d\d:\d\d"
        check = EXPORT["_content"]
        self.assertIn(pattern, check("src/sample.py", pattern))
        for drive in (b"d:" + rb"\d\photos", b"Z:" + rb"\other\file"):
            with self.assertRaisesRegex(ValueError, "private"):
                check("src/sample.py", pattern + b"\n" + drive)

    def test_redistribution_keeps_existing_mark_and_encoding(self):
        marked = b"\xef\xbb\xbf// SPDX-License-Identifier: MPL-2.0\nclass Example {}\n"
        self.assertEqual(EXPORT["_content"]("community/setup.cs", marked), marked)


if __name__ == "__main__":
    unittest.main()
