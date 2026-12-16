import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

VALIDATOR = Path(__file__).resolve().parents[1] / "scripts" / "validate.py"
SHARED = ("intake-checklists.md", "answer-template.md", "verification-protocol.md", "source-policy.md", "topic-map.md", "style-guide.md")


def make_root(base: Path) -> Path:
    root = base / "repo"
    refs = root / "references"
    pack = refs / "states" / "dc"
    cat = refs / "catalogs" / "dc.md"
    pack.mkdir(parents=True)
    (refs / "states").mkdir(exist_ok=True)
    (refs / "catalogs").mkdir(exist_ok=True)
    for filename in SHARED:
        (refs / filename).write_text("# Generic shared guidance\n", encoding="utf-8")
    (root / "SKILL.md").write_text("---\nname: sample\ndescription: Jurisdiction research skill.\n---\n", encoding="utf-8")
    (root / "README.md").write_text("See references/topic-catalog.md.\n", encoding="utf-8")
    (root / "scripts").mkdir()
    source_builder = VALIDATOR.parent / "build-topic-index.py"
    (root / "scripts" / "build-topic-index.py").write_text(source_builder.read_text(encoding="utf-8"), encoding="utf-8")
    (pack / "profile.md").write_text("---\njurisdiction: dc\njurisdiction_type: district\npack_status: scaffold\nlocal_layers:\n  - none\nstate_specific_laws: []\nfile_variants:\n  local_layer: null\n  intake_extra: null\nspecial_regimes: []\n---\n", encoding="utf-8")
    (pack / "overview.md").write_text("# Overview\n\n待核实。\n\n## Known pitfalls\n待核实。\n\n## Recommended second-source type\n待核实。\n", encoding="utf-8")
    (pack / "sources.md").write_text("# Sources\n\n待核实。\n", encoding="utf-8")
    (pack / "inventory-log.md").write_text("| Page title | URL | Access date | Services observed | Evidence status |\n|---|---|---|---|---|\n", encoding="utf-8")
    (pack / "commercial-services-inventory.md").write_text("## Category summary\n\n| Category | Verified independent providers | Classification |\n|---|---:|---|\n\n## Provider evidence log\n\n| Category | Provider | Parent | Page title | URL | Access date | Service evidence | Status |\n|---|---|---|---|---|---|---|---|\n", encoding="utf-8")
    (pack / "verification-notes.md").write_text("## Known pitfalls\n待核实。\n\n## Recommended second-source type\n待核实。\n", encoding="utf-8")
    cat.write_text("# DC Catalog\n\n| Category | Topic/service | Lead authority | Reference files | Coverage |\n|---|---|---|---|---|\n", encoding="utf-8")
    source_registry = Path(__file__).resolve().parents[1] / "references" / "jurisdictions.yaml"
    (refs / "jurisdictions.yaml").write_text(source_registry.read_text(encoding="utf-8"), encoding="utf-8")
    return root


class ValidateTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = make_root(Path(self.temp.name))

    def tearDown(self):
        self.temp.cleanup()

    def run_validation(self):
        result = subprocess.run([sys.executable, str(VALIDATOR), "--root", str(self.root)], capture_output=True, text=True)
        self.assertNotIn("Traceback", result.stdout + result.stderr)
        return result.returncode, result.stdout + result.stderr

    def test_valid_minimal_scaffold_passes(self):
        code, output = self.run_validation()
        self.assertEqual(code, 0, output)

    def test_scaffold_cannot_claim_unverified_inventory_row(self):
        inv=self.root/"references/states/dc/inventory-log.md"
        inv.write_text(inv.read_text()+"| 待核实 | 待核实 | 待核实 | 待核实 | unverified |\n")
        self.assertNotEqual(self.run_validation()[0],0)

    def test_invalid_pack_status_fails(self):
        p=self.root/"references/states/dc/profile.md"; p.write_text(p.read_text().replace("pack_status: scaffold","pack_status: invalid"))
        self.assertNotEqual(self.run_validation()[0],0)

    def test_missing_profile_field_fails(self):
        p=self.root/"references/states/dc/profile.md"; p.write_text(p.read_text().replace("jurisdiction_type: district\n",""))
        self.assertNotEqual(self.run_validation()[0],0)

    def test_orphan_state_directory_fails(self):
        (self.root/"references/states/zz").mkdir()
        self.assertNotEqual(self.run_validation()[0],0)

    def test_orphan_catalog_fails(self):
        (self.root/"references/catalogs/zz.md").write_text("# orphan\n")
        self.assertNotEqual(self.run_validation()[0],0)

    def test_dc_catalog_without_pack_fails(self):
        import shutil
        shutil.rmtree(self.root/"references/states/dc")
        self.assertNotEqual(self.run_validation()[0],0)

    def test_missing_local_variant_fails(self):
        p=self.root/"references/states/dc/profile.md"; s=p.read_text().replace("local_layer: null","local_layer: local.md"); p.write_text(s)
        self.assertNotEqual(self.run_validation()[0],0)

    def test_overview_hardcoded_rate_fails(self):
        p=self.root/"references/states/dc/overview.md"; p.write_text("Rate is $5.00.\n")
        self.assertNotEqual(self.run_validation()[0],0)

    def test_complete_pack_with_placeholder_inventory_fails(self):
        p=self.root/"references/states/dc/profile.md"; p.write_text(p.read_text().replace("pack_status: scaffold","pack_status: complete"))
        inv=self.root/"references/states/dc/inventory-log.md"; inv.write_text("| Page title | URL | Access date | Services observed | Evidence status |\n|---|---|---|---|---|\n| 待核实 | 待核实 | 待核实 | 待核实 | unverified |\n")
        self.assertNotEqual(self.run_validation()[0],0)

    def test_duplicate_parent_brand_fails(self):
        p=self.root/"references/states/dc/commercial-services-inventory.md"
        s=p.read_text()+"| formation | Brand A | Parent LLC | Page | https://example.com/a | 2026-12-15 | service | verified |\n| formation | Brand B | Parent LLC | Page | https://example.com/b | 2026-12-15 | service | verified |\n"
        p.write_text(s)
        self.assertNotEqual(self.run_validation()[0],0)

    def test_shared_ny_term_fails(self):
        p=self.root/"references/style-guide.md"; p.write_text("NY rule\n")
        self.assertNotEqual(self.run_validation()[0],0)

    def test_homogeneous_research_catalog_fails(self):
        p=self.root/"references/states/dc/profile.md"; p.write_text(p.read_text().replace("pack_status: scaffold","pack_status: research"))
        cat=self.root/"references/catalogs/dc.md"; cat.write_text("| Category | Topic/service | Lead authority | Reference files | Coverage |\n|---|---|---|---|---|\n| tax | tax | Agency | `states/dc/overview.md` | 导航级 |\n| tax | tax2 | Agency | `states/dc/overview.md` | 导航级 |\n")
        self.assertNotEqual(self.run_validation()[0],0)

    def test_malformed_census_format_fails(self):
        p=self.root/"references/states/dc/commercial-services-inventory.md"; p.write_text("## Category summary\n\n| wrong | header |\n|---|---|\n")
        self.assertNotEqual(self.run_validation()[0],0)


if __name__ == "__main__":
    unittest.main()
