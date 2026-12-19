import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PYTHON = sys.executable


class PackageTests(unittest.TestCase):
    def run_checker(self, archive):
        return subprocess.run([PYTHON, str(ROOT / "scripts" / "check-package.py"), str(archive)], cwd=ROOT, capture_output=True, text=True)

    def test_build_package_has_root_skill_and_compiled_ny(self):
        result = subprocess.run([PYTHON, str(ROOT / "scripts" / "build-package.py")], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        archive = ROOT / "dist" / "us-state-tax-advisor-0.2.0.zip"
        with zipfile.ZipFile(archive) as bundle:
            names = set(bundle.namelist())
            topics = bundle.read("references/states/ny-topics.md").decode("utf-8")
        self.assertIn("SKILL.md", names)
        self.assertEqual({name for name in names if name.startswith("references/states/ny")}, {"references/states/ny.md", "references/states/ny-topics.md", "references/states/ny-evidence.md"})
        self.assertIn("## Topic catalog", topics)
        self.assertIn("| Tax—individual |", topics)
        self.assertEqual(sum(1 for line in topics.splitlines() if line.startswith("| ") and "|---" not in line and "| Topic/service |" not in line), 132)
        self.assertIn("专题级", topics)
        self.assertIn("导航级", topics)
        self.assertIn("未覆盖", topics)
        self.assertNotIn("tests/test_validate.py", names)

    def test_package_checker_rejects_multiple_skill_files(self):
        with tempfile.TemporaryDirectory() as temp:
            archive = Path(temp) / "bad.zip"
            with zipfile.ZipFile(archive, "w") as bundle:
                bundle.writestr("SKILL.md", "---\nname: valid-skill\ndescription: valid\nmetadata:\n  version: 0.1.0\n  author: test\n  display_name_zh: test\n  display_name_en: test\n---\n")
                bundle.writestr("nested/SKILL.md", "duplicate")
            result = self.run_checker(archive)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("exactly one root SKILL.md", result.stdout)

    def test_package_checker_rejects_binary_and_broken_reference(self):
        with tempfile.TemporaryDirectory() as temp:
            archive = Path(temp) / "bad.zip"
            with zipfile.ZipFile(archive, "w") as bundle:
                bundle.writestr("SKILL.md", "---\nname: valid-skill\ndescription: valid\nmetadata:\n  version: 0.1.0\n  author: test\n  display_name_zh: test\n  display_name_en: test\n---\nSee [missing](references/missing.md).\n")
                bundle.writestr("image.png", b"\x89PNG\r\n")
            result = self.run_checker(archive)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("binary or unsupported extension", result.stdout)
            self.assertIn("broken package reference", result.stdout)


if __name__ == "__main__":
    unittest.main()
