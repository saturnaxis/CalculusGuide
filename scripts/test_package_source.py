"""Ensure source bundles extract into an arbitrarily named repository directory."""
import tempfile
import unittest
import zipfile
from pathlib import Path

from package_source import REQUIRED, package_source
from release_metadata import read_version

class PackageSourceTests(unittest.TestCase):
    def test_flat_archive_and_exclusions(self):
        with tempfile.TemporaryDirectory() as temp:
            base = Path(temp)
            root = base / "arbitrary-checkout-name"
            for name in REQUIRED | {"Preamble/anything.md", ".github/extra.yml"}:
                path = root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("0.0.04\n" if name == "VERSION" else name, encoding="utf-8")
            excluded = {"_build/html/index.html", ".git/config", "scripts/__pycache__/test.pyc", "notes.pdf", ".env", "old.zip", "book/_config.yml", "book/Preamble/obsolete.md"}
            for name in excluded:
                path = root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("exclude", encoding="utf-8")
            output = package_source(root, base / "source.zip")
            with zipfile.ZipFile(output) as archive:
                self.assertEqual(set(archive.namelist()), REQUIRED | {"Preamble/anything.md", ".github/extra.yml"})
                self.assertIsNone(archive.testzip())
                extracted = base / "another-checkout"
                archive.extractall(extracted)
            self.assertEqual(read_version(extracted), "0.0.04")
            self.assertTrue((extracted / "README.md").is_file())
            self.assertFalse((extracted / root.name).exists())
            with self.assertRaises(ValueError):
                package_source(root, root / "source.zip")
