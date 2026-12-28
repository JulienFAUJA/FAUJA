# SPDX-License-Identifier: MPL-2.0
import os, tempfile, unittest
from pathlib import Path
from unittest.mock import patch
from FaujaLang import regex_search, regex_native
def execute(root, pattern):
    return regex_search.search((("CUSTOM",pattern,{}),None,("FOLDER",str(root),True)),root,lambda:None)
class NativeRegexTest(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name)
        (self.root/"a.py").write_bytes(b"\xef\xbb\xbf# caf\xc3\xa9\r\nasync def search(x):\r\n    pass\r")
        (self.root/"b.txt").write_text("x😀 café\ndef search(x):\n\n",encoding="utf-8")
        (self.root/"sub").mkdir()
        (self.root/"sub"/"c.py").write_text("def hello():\n    pass\n",encoding="utf-8")
        (self.root/"z.bin").write_bytes(b"def search(\0")
    def test_exact_native_rows(self):
        if not regex_native.available():self.skipTest("optional native package absent")
        pattern=r"(?m)^[ \t]*(?:async[ \t]+)?def[ \t]+search[ \t]*\("
        spec=("CUSTOM",pattern,{})
        with patch.dict(os.environ,{"FAUJA_DISABLE_NATIVE":"1"}):
            ref=execute(self.root,pattern)
        assert len(ref)==2
        got=regex_native.try_search(spec,("FOLDER",str(self.root),True),self.root,lambda:None)
        self.assertEqual(ref,got)
        self.assertEqual(ref,execute(self.root,pattern))
        self.assertTrue(any(x["position"] != len((self.root/"b.txt").read_text(encoding="utf-8").split("def search")[0].encode("utf-8")) for x in ref))
    def test_eligibility(self):
        for p in (r'(?m)^def [A-Za-z_]+',r'hello',r'foo|bar'):
            self.assertTrue(regex_native.eligible(("CUSTOM",p,{})),p)
        for p in (r'\w+',r'\b\w+\b',r'(?m)^$',r'(?P<x>foo)',r'(?i)foo',r'(a)\1',r'(?=foo)',r'a*',r'\N{LATIN SMALL LETTER A}',r'foo\Z'):
            self.assertFalse(regex_native.eligible(("CUSTOM",p,{})),p)
        self.assertFalse(regex_native.eligible(("CUSTOM","foo",{"CONTAINS":"x"})))
    def test_fallback_unicode_empty_groups(self):
        for p in (r'\b\w+\b',r'(?m)^$',r'(?P<name>search)',r'(?:foo)?',r'(?i)DEF'):
            with patch.dict(os.environ,{"FAUJA_DISABLE_NATIVE":"1"}):
                ref=execute(self.root,p)
            self.assertEqual(ref,execute(self.root,p))
    def test_native_error_falls_back(self):
        if not regex_native.available():self.skipTest("optional native package absent")
        (self.root/"bad.py").write_bytes(b"\xff")
        p=r'(?m)^def search'
        with patch.dict(os.environ,{"FAUJA_DISABLE_NATIVE":"1"}):ref=execute(self.root,p)
        self.assertEqual(execute(self.root,p),ref)
    def test_cancelled(self):
        if not regex_native.available():self.skipTest("optional native package absent")
        def stop():raise RuntimeError("cancelled")
        with self.assertRaisesRegex(RuntimeError,"cancelled"):
            regex_native.try_search(("CUSTOM","search",{}),("FOLDER",str(self.root),True),self.root,stop)
    def test_nonrecursive_and_file(self):
        if not regex_native.available():self.skipTest("optional native package absent")
        for source in [("FOLDER",str(self.root),False),("FILE",str(self.root/"b.txt"),False)]:
            prepared=(("CUSTOM","search",{}),None,source)
            with patch.dict(os.environ,{"FAUJA_DISABLE_NATIVE":"1"}):ref=regex_search.search(prepared,self.root,lambda:None)
            self.assertEqual(ref,regex_search.search(prepared,self.root,lambda:None))
if __name__=="__main__":unittest.main()
