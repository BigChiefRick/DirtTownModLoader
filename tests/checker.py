"""Offline format-2 tests for the staging2 additions. No game installation required."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from dt_check import check_mod


class StagingFormat(unittest.TestCase):
    def check(self, manifest="", item=""):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            (root/"mod.toml").write_text(
                'format=2\nid="example"\nname="Test"\nversion=1\n[[item]]\nid="scoop"\nfile="test.toml"\n' + manifest)
            (root/"test.toml").write_text('name="Scoop"\n[[body]]\nname="shell"\n' + item)
            return "\n".join(check_mod(folder).errors)

    def test_attachment(self):
        self.assertEqual(self.check('[[requires]]\nid="carrier"\nmin_version=2', '[hooks]\n[bucket]'), "")
        self.assertIn("needs [hooks]", self.check(item="[bucket]"))
        self.assertIn("incomplete", self.check(item="[hooks]\n[bucket]\nfloor_y=0"))
        self.assertIn("exactly one", self.check(item='[[body]]\nname="second"\n[hooks]'))
        self.assertIn("cannot be combined", self.check(item="[hooks]\n[bracket]"))

    def test_staging3_root(self):
        self.assertIn("omit origin", self.check(item="origin=[0,0,0]"))
        self.assertNotIn("omit origin", self.check(item='[[body]]\nname="bed"\norigin=[0,1,2]'))

    def test_dependencies(self):
        self.assertIn("cannot require itself", self.check('[[requires]]\nid="example"'))
        self.assertIn("duplicate requirement", self.check('[[requires]]\nid="truck"\n[[requires]]\nid="truck"'))
        self.assertIn("min_version", self.check('[[requires]]\nid="truck"\nmin_version="2"'))

    def test_bracket_and_voice(self):
        self.assertIn("needs a [[seat]]", self.check(item="[bracket]"))
        self.assertIn("choose either", self.check(item="[[bed_voice]]\n[[ram_voice]]"))


if __name__ == "__main__":
    unittest.main()
