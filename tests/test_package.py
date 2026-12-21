import subprocess
import shutil
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
import importlib.util


ROOT = Path(__file__).resolve().parents[1]
PYTHON = sys.executable


def skill_version():
    spec = importlib.util.spec_from_file_location("validate_for_package_tests", ROOT / "scripts" / "validate.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.load_profile_text((ROOT / "SKILL.md").read_text(encoding="utf-8-sig"))["metadata"]["version"]


class PackageTests(unittest.TestCase):
    def run_checker(self, archive):
        return subprocess.run([PYTHON, str(ROOT / "scripts" / "check-package.py"), str(archive)], cwd=ROOT, capture_output=True, text=True)

    def test_build_package_has_root_skill_and_compiled_ny(self):
        result = subprocess.run([PYTHON, str(ROOT / "scripts" / "build-package.py")], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        version = skill_version()
        archive = ROOT / "dist" / f"us-state-tax-advisor-{version}.zip"
        with zipfile.ZipFile(archive) as bundle:
            names = set(bundle.namelist())
            topics = bundle.read("references/states/ny-topics.md").decode("utf-8")
            runtime_text = "\n".join(bundle.read(name).decode("utf-8") for name in names if name.endswith(".md"))
            ny_core = bundle.read("references/states/ny.md").decode("utf-8")
        self.assertIn("SKILL.md", names)
        self.assertEqual({name for name in names if name.startswith("references/states/ny")}, {"references/states/ny.md", "references/states/ny-topics.md", "references/states/ny-evidence.md"})
        self.assertIn("## Topic catalog", topics)
        self.assertIn("| Tax—individual |", topics)
        self.assertEqual(sum(1 for line in topics.splitlines() if line.startswith("| ") and "|---" not in line and "| Topic/service |" not in line), 132)
        self.assertIn("专题级", topics)
        self.assertIn("导航级", topics)
        self.assertIn("未覆盖", topics)
        self.assertNotIn("tests/test_validate.py", names)
        self.assertNotIn("evidence_schema_version", ny_core)
        self.assertNotIn("evidence/raw/", runtime_text)
        self.assertFalse(any("capture-evidence.py" in name or "ingest-captures.py" in name for name in names))

    def test_mixed_51_jurisdiction_fixture_stays_within_package_limit(self):
        ids = "al ak az ar ca co ct de fl ga hi id il in ia ks ky la me md ma mi mn ms mo mt ne nv nh nj nm ny nc nd oh ok or pa ri sc sd tn tx ut vt va wa wv wi wy dc".split()
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "scripts").mkdir()
            (root / "references" / "states").mkdir(parents=True)
            (root / "references" / "catalogs").mkdir(parents=True)
            shutil.copy(ROOT / "scripts" / "build-package.py", root / "scripts" / "build-package.py")
            shutil.copy(ROOT / "scripts" / "validate.py", root / "scripts" / "validate.py")
            shutil.copy(ROOT / "scripts" / "evidence_constants.py", root / "scripts" / "evidence_constants.py")
            fixture_version = skill_version()
            (root / "SKILL.md").write_text(
                "---\nname: us-state-tax-advisor\ndescription: Route jurisdiction tax questions.\nmetadata:\n  version: {}\n  author: Fixture\n  display_name_zh: Fixture\n  display_name_en: Fixture\n---\nExample.\n".format(fixture_version),
                encoding="utf-8",
            )
            registry = ["jurisdictions:"]
            for index, sid in enumerate(ids):
                status = "scaffold" if index % 4 == 0 else ("routing", "research", "complete")[index % 3]
                if sid == "ny":
                    status = "research"
                jtype = "district" if sid == "dc" else "state"
                registry.extend([f"  - id: {sid}", f"    name: Fixture {sid.upper()}", f"    type: {jtype}", f"    pack_status: {status}"])
                if status == "scaffold":
                    continue
                pack = root / "references" / "states" / sid
                pack.mkdir()
                for filename in ("profile.md", "overview.md", "sources.md", "inventory-log.md", "commercial-services-inventory.md", "verification-notes.md"):
                    (pack / filename).write_text(f"# {sid} {filename}\n", encoding="utf-8")
                (root / "references" / "catalogs" / f"{sid}.md").write_text(
                    "| Category | Topic/service | Lead authority | Reference files | Coverage |\n|---|---|---|---|---|\n"
                    f"| Filing | Fixture {sid.upper()} topic | Agency | `states/{sid}/topic.md` | 导航级 |\n",
                    encoding="utf-8",
                )
            (root / "references" / "jurisdictions.yaml").write_text("\n".join(registry) + "\n", encoding="utf-8")
            for filename in ("intake-checklists.md", "answer-template.md", "source-policy.md", "verification-protocol.md", "style-guide.md", "topic-map.md", "state-pack-template.md", "topic-catalog.md"):
                (root / "references" / filename).write_text(f"# {filename}\n", encoding="utf-8")
            result = subprocess.run([PYTHON, str(root / "scripts" / "build-package.py"), "--output-dir", str(root / "dist")], cwd=root, capture_output=True, text=True, encoding="utf-8", errors="replace")
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            archive = root / "dist" / "us-state-tax-advisor-{}.zip".format(fixture_version)
            with zipfile.ZipFile(archive) as bundle:
                names = bundle.namelist()
                self.assertLessEqual(len(names), 300)
                ny_files = {name for name in names if name.startswith("references/states/ny")}
                self.assertEqual(ny_files, {"references/states/ny.md", "references/states/ny-topics.md", "references/states/ny-evidence.md"})
                ny_topics = bundle.read("references/states/ny-topics.md").decode("utf-8")
                self.assertIn("| Fixture NY topic |", ny_topics)

    def test_package_checker_rejects_unlinked_residual_state_path(self):
        with tempfile.TemporaryDirectory() as temp:
            archive = Path(temp) / "bad-path.zip"
            with zipfile.ZipFile(archive, "w") as bundle:
                bundle.writestr("SKILL.md", "---\nname: valid-skill\ndescription: valid\nmetadata:\n  version: 0.1.0\n  author: test\n  display_name_zh: test\n  display_name_en: test\n---\nResidual reference states/ca/unpacked.md\n")
            result = self.run_checker(archive)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("broken package path", result.stdout)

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

    def test_package_checker_rejects_evidence_paths(self):
        with tempfile.TemporaryDirectory() as temp:
            archive = Path(temp) / "evidence.zip"
            with zipfile.ZipFile(archive, "w") as bundle:
                bundle.writestr("SKILL.md", "---\nname: valid-skill\ndescription: valid\nmetadata:\n  version: 0.1.0\n  author: test\n  display_name_zh: test\n  display_name_en: test\n---\n")
                bundle.writestr("references/evidence/raw/ca/page.json", "{}")
            result = self.run_checker(archive)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("evidence/", result.stdout)


if __name__ == "__main__":
    unittest.main()
