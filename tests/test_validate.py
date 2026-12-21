import subprocess
import os
import json
import gzip
import hashlib
import sys
import tempfile
import unittest
from pathlib import Path

VALIDATOR = Path(__file__).resolve().parents[1] / "scripts" / "validate.py"
_PATH_WRITE_TEXT = Path.write_text


def _write_text_utf8(path, data, encoding=None, errors=None, newline=None):
    return _PATH_WRITE_TEXT(path, data, encoding=encoding or "utf-8", errors=errors, newline=newline)


Path.write_text = _write_text_utf8

CODES = "al ak az ar ca co ct de fl ga hi id il in ia ks ky la me md ma mi mn ms mo mt ne nv nh nj nm ny nc nd oh ok or pa ri sc sd tn tx ut vt va wa wv wi wy dc".split()
SHARED = ("intake-checklists.md", "answer-template.md", "verification-protocol.md", "source-policy.md", "topic-map.md", "style-guide.md")


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    if isinstance(text, bytes):
        path.write_bytes(text)
    else:
        path.write_text(text, encoding="utf-8", newline="\n")


def registry(status="scaffold", dc_status=None):
    rows = ["jurisdictions:"]
    for code in CODES:
        rows += ["  - id: {}".format(code), "    name: Fixture{}".format(code.upper()), "    type: {}".format("district" if code == "dc" else "state"), "    pack_status: {}".format((dc_status or status) if code == "dc" else "scaffold")]
        if code == "dc": rows.append("    min_inventory_rows: 8")
    return "\n".join(rows) + "\n"


def make_root(base, status="scaffold"):
    root = base / "repo"
    refs = root / "references"
    pack = refs / "states" / "dc"
    for filename in SHARED:
        write(refs / filename, "# Generic shared guidance\n")
    write(root / "SKILL.md", "---\nname: fixture\ndescription: Research tax by jurisdiction.\nmetadata:\n  version: 0.1.0\n  author: Fixture\n  display_name_zh: Fixture\n  display_name_en: Fixture\n---\n")
    write(root / "README.md", "See generated jurisdiction index.\n")
    (root / "scripts").mkdir(parents=True)
    src = VALIDATOR.parent
    for filename in ("validate.py", "build-topic-index.py", "scaffold-state.py", "capture-evidence.py", "attempt-report.py", "status-report.py", "evidence_constants.py"):
        write(root / "scripts" / filename, (src / filename).read_text(encoding="utf-8"))
    write(refs / "jurisdictions.yaml", registry(dc_status=status))
    attestation = "" if status != "complete" else "completion_attestation:\n  reviewer: Reviewer\n  review_date: 2026-12-18\n  evidence_commit: abc123\n"
    evidence = "local_layers_evidence:\n  - layer: none\n    evidence_url: https://agency.gov/page0\n"
    profile = "---\njurisdiction: dc\njurisdiction_type: district\npack_status: {}\nevidence_schema_version: 2\nlocal_layers:\n  - none\nstate_specific_laws: []\nfile_variants:\n  local_layer: null\n  intake_extra: null\nspecial_regimes: []\n{}leak_terms: []\n{}---\n".format(status, evidence, attestation)
    write(pack / "profile.md", profile)
    write(pack / "overview.md", "# Overview\n\n待核实。\n\n## Known pitfalls\n待核实。\n\n## Recommended second-source type\n待核实。\n")
    write(pack / "sources.md", "| Domain | Authority type | Entry URL | Why official |\n|---|---|---|---|\n")
    write(pack / "inventory-log.md", "| Category | Page title | URL | Access date | Services observed | Evidence status | Capture ID |\n|---|---|---|---|---|---|---|\n")
    write(pack / "commercial-services-inventory.md", "## Category summary\n\n| Category | Verified independent providers | Classification |\n|---|---:|---|\n\n## Provider evidence log\n\n| Category | Provider | Parent | Page title | URL | Access date | Service evidence | Status |\n|---|---|---|---|---|---|---|---|\n")
    write(pack / "verification-notes.md", "## Known pitfalls\n待核实。\n\n## Recommended second-source type\n待核实。\n")
    write(refs / "catalogs" / "dc.md", "| Category | Topic/service | Lead authority | Reference files | Coverage |\n|---|---|---|---|---|\n")
    for filename in SHARED:
        write(refs / filename, "# Generic shared guidance\n")
    subprocess.run([sys.executable, str(root / "scripts/status-report.py"), "--root", str(root)], check=True, capture_output=True, text=True)
    return root


def promote_to_routing(root):
    pack = root / "references/states/dc"
    p = pack / "profile.md"
    p.write_text(p.read_text(encoding="utf-8").replace("pack_status: scaffold", "pack_status: routing"), encoding="utf-8")
    reg = root / "references/jurisdictions.yaml"
    reg.write_text(reg.read_text().replace("pack_status: scaffold\n    min_inventory_rows", "pack_status: routing\n    min_inventory_rows"), encoding="utf-8")
    write(pack / "sources.md", "| Domain | Authority type | Entry URL | Why official |\n|---|---|---|---|\n| agency.gov | state-agency | https://agency.gov/ | Official government agency domain. |\n")
    categories = ["business filing", "tax", "labor/UI/workers comp", "industry regulator", "charity", "business portal", "local"]
    lines = ["| Category | Page title | URL | Access date | Services observed | Evidence status | Capture ID |", "|---|---|---|---|---|---|---|"]
    for n in range(8):
        category = categories[n % len(categories)]
        capture_id = "evidence/raw/dc/page{}.json".format(n)
        capture_path = root / capture_id
        body = ('<!doctype html><html><head><title>{} Agency department page {}</title></head><body><main><h1>{} Agency page {}</h1><a href="/service{}">{} listed service {}</a></main></body></html>'.format(category,n,category,n,n,category,n)).encode("utf-8")
        snapshot_id = "evidence/raw/dc/page{}.html.gz".format(n)
        write(root / snapshot_id, gzip.compress(body, mtime=0))
        write(capture_path, json.dumps({
            "jurisdiction": "dc", "category": category, "requested_url": "https://agency.gov/page{}".format(n),
            "final_url": "https://agency.gov/page{}".format(n), "redirect_chain": [], "http_status": 200,
            "page_title": "{} Agency department page {}".format(category,n), "h1": "{} Agency page {}".format(category,n),
            "links": [{"text": "{} listed service {}".format(category,n), "url": "/service{}".format(n), "scope": "main"}], "response_sha256": hashlib.sha256(body).hexdigest(),
            "headings": [{"level": 1, "text": "{} Agency page {}".format(category,n), "scope": "main"}], "decoded_charset": "utf-8",
            "response_snapshot": snapshot_id, "block_signals": [], "captured_at_utc": "2026-12-18T12:00:00Z", "capture_status": "captured",
        }))
        lines.append("| {} | {} Agency department page {} | https://agency.gov/page{} | 2026-12-18 | {} listed service {}; single-service | verified | {} |".format(category, category, n, n, category, n, capture_id))
    write(pack / "inventory-log.md", "\n".join(lines) + "\n")
    census = pack / "commercial-services-inventory.md"
    census.write_text(census.read_text(encoding="utf-8").replace("| Category | Verified independent providers | Classification |\n|---|---:|---|", "| Category | Verified independent providers | Classification |\n|---|---:|---|\n| Tax | 0 | below-threshold-with-count: 0 |"), encoding="utf-8")
    write(pack / "topic.md", "# Topic\n\n## Authorities\nAgency.\n\n## Topics\nTopic.\n\n## Official links\nhttps://agency.gov/a https://agency.gov/b https://agency.gov/c\n\n## Known pitfalls\nVerify scope.\n\n## Recommended second-source type\nStatute or another agency.\n")
    write(root / "references/catalogs/dc.md", "| Category | Topic/service | Lead authority | Reference files | Coverage |\n|---|---|---|---|---|\n| Tax | Personal tax | Agency | `states/dc/topic.md` | 导航级 |\n| Business | Entity filings | Agency | `states/dc/topic.md` | 未覆盖 |\n")
    write(root / "evals/states/dc.md", "# DC evals\n")
    subprocess.run([sys.executable, str(root / "scripts/status-report.py"), "--root", str(root)], check=True, capture_output=True, text=True)


class ValidatorTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = make_root(Path(self.tmp.name))

    def tearDown(self): self.tmp.cleanup()

    def run_validation(self):
        result = subprocess.run([sys.executable, str(VALIDATOR), "--root", str(self.root)], capture_output=True, text=True, encoding="utf-8", errors="replace", env={**os.environ, "PYTHONUTF8": "1"})
        output = result.stdout + result.stderr
        self.assertNotIn("Traceback", output)
        return result.returncode, output

    def assert_error(self, keyword):
        code, output = self.run_validation()
        self.assertNotEqual(code, 0, output)
        self.assertIn(keyword.lower(), output.lower())

    def test_minimal_scaffold_positive(self): self.assertEqual(self.run_validation()[0], 0, self.run_validation()[1])

    def test_schema2_capture_positive(self):
        promote_to_routing(self.root)
        self.assertEqual(self.run_validation()[0], 0, self.run_validation()[1])

    def test_kept_scaffold_attempt_minimum_enforced(self):
        write(self.root / "docs/batch-notes/attempts/dc.md", "# DC attempts\nDisposition: exhausted\nNext action: finish evidence.\n")
        self.assert_error("exhausted attempts requires at least 16 capture attempts")

    def test_kept_scaffold_attempt_report_positive(self):
        write(self.root / "docs/batch-notes/attempts/dc.md", "# DC attempts\nDisposition: exhausted\nNext action: finish evidence.\n")
        categories = ["business filing", "tax", "labor/UI/workers comp", "industry regulator", "charity", "business portal", "local"]
        for index in range(16):
            category = categories[index % len(categories)]
            write(self.root / "evidence/raw/dc/attempt{}.json".format(index), json.dumps({"category": category, "capture_status": "blocked"}))
        report = subprocess.check_output(
            [sys.executable, str(self.root / "scripts" / "attempt-report.py"), "--state", "dc", "--root", str(self.root)],
            text=True,
            encoding="utf-8",
        )
        with (self.root / "docs/batch-notes/attempts/dc.md").open("a", encoding="utf-8", newline="\n") as handle:
            handle.write("\n## attempt-report.py output\n\n" + report)
        subprocess.run([sys.executable, str(self.root / "scripts/status-report.py"), "--root", str(self.root)], check=True, capture_output=True, text=True)
        self.assertEqual(self.run_validation()[0], 0, self.run_validation()[1])

    def test_kept_scaffold_attempt_report_required(self):
        write(self.root / "docs/batch-notes/attempts/dc.md", "# DC attempts\nDisposition: exhausted\nNext action: finish evidence.\n")
        categories = ["business filing", "tax", "labor/UI/workers comp", "industry regulator", "charity", "business portal", "local"]
        for index in range(16):
            category = categories[index % len(categories)]
            write(self.root / "evidence/raw/dc/attempt{}.json".format(index), json.dumps({"category": category, "capture_status": "blocked"}))
        self.assert_error("pasted attempt-report.py output")

    def test_kept_scaffold_no_content_requires_followup(self):
        attempt_file = self.root / "docs/batch-notes/attempts/dc.md"
        write(attempt_file, "# DC attempts\nDisposition: exhausted\nNext action: finish evidence.\n")
        categories = ["business filing", "tax", "labor/UI/workers comp", "industry regulator", "charity", "business portal", "local"]
        for index in range(16):
            category = categories[index % len(categories)]
            status = "no-content" if index == 0 else "blocked"
            write(self.root / "evidence/raw/dc/attempt{}.json".format(index), json.dumps({
                "category": category,
                "capture_status": status,
                "requested_url": "https://agency.gov/empty" if index == 0 else "https://agency.gov/{}".format(index),
            }))
        report = subprocess.check_output(
            [sys.executable, str(self.root / "scripts" / "attempt-report.py"), "--state", "dc", "--root", str(self.root)],
            text=True,
            encoding="utf-8",
        )
        with attempt_file.open("a", encoding="utf-8", newline="\n") as handle:
            handle.write("\n## attempt-report.py output\n\n" + report)
        self.assert_error("no-content pages require a No-content follow-up section")

    def test_status_reason_code_contradiction_rejected(self):
        path = self.root / "docs/status/reasons.yaml"
        text = path.read_text(encoding="utf-8")
        start = text.index('  - id: "dc"')
        stop = text.find("  - id:", start + 3)
        if stop < 0: stop = len(text)
        block = __import__("re").sub(r"(?ms)(^    reason_codes:)(?:\s*\[\]|(?:\n      - .*?)*)(?=\n    next_action:)", '    reason_codes:\n      - "BLOCKED_ANTIBOT"', text[start:stop], count=1)
        path.write_text(text[:start] + block + text[stop:], encoding="utf-8")
        self.assert_error("blocked_antibot contradicts capture data")

    def test_status_reason_missing_entry_rejected(self):
        path = self.root / "docs/status/reasons.yaml"
        text = path.read_text(encoding="utf-8")
        match = __import__("re").search(r'(?ms)^  - id: "dc"\n.*?(?=^  - id:|\Z)', text)
        self.assertIsNotNone(match)
        path.write_text(text[:match.start()] + text[match.end():], encoding="utf-8")
        self.assert_error("status reasons missing jurisdiction dc")

    def test_not_attempted_with_capture_rejected(self):
        promote_to_routing(self.root)
        path = self.root / "docs/status/reasons.yaml"
        text = path.read_text(encoding="utf-8")
        match = __import__("re").search(r'(?ms)^  - id: "dc"\n.*?(?=^  - id:|\Z)', text)
        self.assertIsNotNone(match)
        block = match.group(0).replace('    attempted: "6–15"', '    attempted: "0"').replace('    reason_codes:\n      - "PROMOTED"', '    reason_codes:\n      - "NOT_ATTEMPTED"')
        path.write_text(text[:match.start()] + block + text[match.end():], encoding="utf-8")
        self.assert_error("not_attempted contradicts existing capture data")

    def test_blocked_capture_cannot_be_verified(self):
        promote_to_routing(self.root)
        capture_path = self.root / "evidence/raw/dc/page0.json"
        data = json.loads(capture_path.read_text(encoding="utf-8"))
        data["capture_status"] = "blocked"
        capture_path.write_text(json.dumps(data), encoding="utf-8")
        self.assert_error("blocked capture cannot be verified")

    def test_capture_title_mismatch_rejected(self):
        promote_to_routing(self.root)
        capture_path = self.root / "evidence/raw/dc/page0.json"
        data = json.loads(capture_path.read_text(encoding="utf-8"))
        data["page_title"] = "Different page title"
        capture_path.write_text(json.dumps(data), encoding="utf-8")
        self.assert_error("page title does not match capture")

    def test_capture_service_must_be_observed(self):
        promote_to_routing(self.root)
        inventory = self.root / "references/states/dc/inventory-log.md"
        inventory.write_text(inventory.read_text(encoding="utf-8").replace("business filing listed service 0", "Invented service"), encoding="utf-8")
        self.assert_error("service item not present in capture")

    def test_fragment_service_item_fails_exact_match(self):
        promote_to_routing(self.root)
        inventory = self.root / "references/states/dc/inventory-log.md"
        inventory.write_text(inventory.read_text(encoding="utf-8").replace("business filing listed service 0", "ister"), encoding="utf-8")
        self.assert_error("service item not present in capture")

    def test_verified_capture_without_snapshot_fails(self):
        promote_to_routing(self.root)
        capture_path = self.root / "evidence/raw/dc/page0.json"
        data = json.loads(capture_path.read_text(encoding="utf-8"))
        (self.root / data["response_snapshot"]).unlink()
        self.assert_error("snapshot file missing")

    def test_verified_capture_snapshot_hash_mismatch_fails(self):
        promote_to_routing(self.root)
        capture_path = self.root / "evidence/raw/dc/page0.json"
        data = json.loads(capture_path.read_text(encoding="utf-8"))
        snapshot = self.root / data["response_snapshot"]
        snapshot.write_bytes(gzip.compress(b"tampered", mtime=0))
        self.assert_error("snapshot sha-256 mismatch")

    def test_verified_capture_snapshot_reparse_mismatch_fails(self):
        promote_to_routing(self.root)
        capture_path = self.root / "evidence/raw/dc/page0.json"
        data = json.loads(capture_path.read_text(encoding="utf-8"))
        data["links"] = []
        capture_path.write_text(json.dumps(data), encoding="utf-8")
        self.assert_error("snapshot reparse links mismatch")

    def test_no_content_capture_cannot_be_verified(self):
        promote_to_routing(self.root)
        capture_path = self.root / "evidence/raw/dc/page0.json"
        data = json.loads(capture_path.read_text(encoding="utf-8"))
        data.update({"capture_status": "no-content", "page_title": "", "h1": "", "links": [], "headings": []})
        capture_path.write_text(json.dumps(data), encoding="utf-8")
        self.assert_error("no-content capture cannot be verified")

    def test_capture_date_mismatch_rejected(self):
        promote_to_routing(self.root)
        inventory = self.root / "references/states/dc/inventory-log.md"
        inventory.write_text(inventory.read_text(encoding="utf-8").replace("2026-12-18", "2026-12-19", 1), encoding="utf-8")
        self.assert_error("access date differs from capture UTC date")

    def test_capture_file_missing_rejected(self):
        promote_to_routing(self.root)
        (self.root / "evidence/raw/dc/page0.json").unlink()
        self.assert_error("capture file missing")

    def test_ny_legacy_manual_scaffold_passes(self):
        refs = self.root / "references"
        (refs / "states/dc").rename(refs / "states/ny")
        (refs / "catalogs/dc.md").rename(refs / "catalogs/ny.md")
        profile = refs / "states/ny/profile.md"
        text = profile.read_text(encoding="utf-8").replace("jurisdiction: dc", "jurisdiction: ny").replace("jurisdiction_type: district", "jurisdiction_type: state").replace("evidence_schema_version: 2", "evidence_schema_version: 1\nevidence_provenance: legacy-manual")
        profile.write_text(text, encoding="utf-8")
        inventory = refs / "states/ny/inventory-log.md"
        inventory.write_text(inventory.read_text(encoding="utf-8").replace(" | Capture ID |", " |").replace("|---|---|---|---|---|---|---|", "|---|---|---|---|---|---|"), encoding="utf-8")
        self.assertEqual(self.run_validation()[0], 0, self.run_validation()[1])

    def test_legacy_manual_cannot_be_complete(self):
        p = self.root / "references/states/dc/profile.md"
        p.write_text(p.read_text(encoding="utf-8").replace("evidence_schema_version: 2", "evidence_schema_version: 1\nevidence_provenance: legacy-manual").replace("pack_status: scaffold", "pack_status: complete"), encoding="utf-8")
        self.assert_error("legacy-manual evidence cannot be complete")

    def test_invalid_status_error_text(self):
        p=self.root/"references/states/dc/profile.md"; p.write_text(p.read_text(encoding="utf-8").replace("pack_status: scaffold","pack_status: invalid")); self.assert_error("invalid pack_status")

    def test_missing_profile_field_error_text(self):
        p=self.root/"references/states/dc/profile.md"; p.write_text(p.read_text(encoding="utf-8").replace("state_specific_laws: []\n","")); self.assert_error("missing fields")

    def test_crlf_scaffold_positive(self):
        for p in (self.root/"references/states/dc/profile.md", self.root/"references/states/dc/sources.md"):
            p.write_bytes(p.read_bytes().replace(b"\n",b"\r\n"))
        self.assertEqual(self.run_validation()[0], 0, self.run_validation()[1])

    def test_yaml_inline_comment_quotes_nested_list(self):
        sys.path.insert(0,str(VALIDATOR.parent)); import validate
        parsed=validate.parse_yaml_subset('root: "https://agency.gov/a:b" # tail\nitems:\n  - name: one\n    children:\n      - alpha\n      - beta\n')
        self.assertEqual(parsed["root"],"https://agency.gov/a:b"); self.assertEqual(parsed["items"][0]["children"],["alpha","beta"])

    def test_orphan_pack_error(self): (self.root/"references/states/zz").mkdir(); self.assert_error("orphan pack")
    def test_orphan_catalog_error(self): write(self.root/"references/catalogs/zz.md","orphan\n"); self.assert_error("orphan catalog")
    def test_missing_catalog_pack_error(self):
        promote_to_routing(self.root); import shutil; shutil.rmtree(self.root/"references/states/dc"); self.assert_error("non-scaffold pack")

    def test_profile_missing_variant_error(self):
        p=self.root/"references/states/dc/profile.md"; p.write_text(p.read_text(encoding="utf-8").replace("local_layer: null","local_layer: absent.md")); self.assert_error("file_variants missing")

    def test_source_wrong_header_error(self):
        write(self.root/"references/states/dc/sources.md","| wrong | header |\n|---|---|\n"); promote_to_routing(self.root); write(self.root/"references/states/dc/sources.md","| wrong | header |\n|---|---|\n"); self.assert_error("sources table invalid")

    def test_source_example_domain_rejected(self):
        promote_to_routing(self.root); p=self.root/"references/states/dc/sources.md"; p.write_text(p.read_text(encoding="utf-8").replace("agency.gov","example.com")); self.assert_error("reserved example domain")

    def test_source_exception_over_half_rejected(self):
        promote_to_routing(self.root); p=self.root/"references/states/dc/sources.md"; p.write_text(p.read_text(encoding="utf-8")+"| blog.com | legal-text | https://blog.com/ | exception: independent blog. |\n| blog2.com | legal-text | https://blog2.com/ | exception: another blog. |\n"); self.assert_error("exception sources exceed half")

    def test_inventory_category_required(self):
        promote_to_routing(self.root); p=self.root/"references/states/dc/inventory-log.md"; p.write_text(p.read_text(encoding="utf-8").replace("| business filing |","| unsupported |",1)); self.assert_error("invalid category")

    def test_inventory_row_minimum(self):
        promote_to_routing(self.root); p=self.root/"references/states/dc/inventory-log.md"; p.write_text("\n".join(p.read_text(encoding="utf-8").splitlines()[:4])+"\n"); self.assert_error("min_inventory_rows")

    def test_inventory_official_host_positive(self):
        promote_to_routing(self.root); self.assertEqual(self.run_validation()[0],0,self.run_validation()[1])

    def test_inventory_unlisted_host_rejected(self):
        promote_to_routing(self.root); p=self.root/"references/states/dc/inventory-log.md"; p.write_text(p.read_text(encoding="utf-8").replace("agency.gov/page0","outsider.gov/page0")); self.assert_error("not whitelisted")

    def test_topic_reference_core_file_rejected(self):
        promote_to_routing(self.root); p=self.root/"references/catalogs/dc.md"; p.write_text(p.read_text(encoding="utf-8").replace("states/dc/topic.md","states/dc/overview.md")); self.assert_error("cannot use core file")

    def test_catalog_missing_topic_reference_rejected(self):
        promote_to_routing(self.root); prof=self.root/"references/states/dc/profile.md"; prof.write_text(prof.read_text(encoding="utf-8").replace("pack_status: routing","pack_status: research"),encoding="utf-8"); reg=self.root/"references/jurisdictions.yaml"; reg.write_text(reg.read_text(encoding="utf-8").replace("pack_status: routing","pack_status: research"),encoding="utf-8"); p=self.root/"references/catalogs/dc.md"; p.write_text(p.read_text(encoding="utf-8").replace("`states/dc/topic.md`","")); self.assert_error("requires topic references")

    def test_valid_complete_pack_positive(self):
        pack=self.root/"references/states/dc"; prof=pack/"profile.md"; profile=prof.read_text(encoding="utf-8").replace("pack_status: scaffold","pack_status: complete").replace("special_regimes: []","special_regimes: []\ncompletion_attestation:\n  reviewer: Independent reviewer\n  review_date: 2026-12-18\n  evidence_commit: fixture123"); prof.write_text(profile,encoding="utf-8")
        reg=self.root/"references/jurisdictions.yaml"; reg_text=reg.read_text(encoding="utf-8").replace("id: dc\n    name: FixtureDC\n    type: district\n    pack_status: scaffold","id: dc\n    name: FixtureDC\n    type: district\n    pack_status: complete"); reg.write_text(reg_text,encoding="utf-8")
        src="| Domain | Authority type | Entry URL | Why official |\n|---|---|---|---|\n| agency.gov | district-agency | https://agency.gov/ | Official government agency portal. |\n".replace("district-agency","local-agency")
        (pack/"sources.md").write_text(src,encoding="utf-8")
        categories=["business filing","tax","labor/UI/workers comp","industry regulator","charity","business portal","local"]
        rows=["| Category | Page title | URL | Access date | Services observed | Evidence status | Capture ID |","|---|---|---|---|---|---|---|"]
        for n,category in enumerate(categories+['tax']):
            path=['page0','b','c'][n] if n<3 else 'page{}'.format(n)
            capture_id="evidence/raw/dc/complete{}.json".format(n)
            body = ('<html><head><title>{} verified agency page {}</title></head><body><main><h1>{} verified page {}</h1><a href="/service">{} public service directory entry</a></main></body></html>'.format(category,n,category,n,category)).encode("utf-8")
            snapshot_id = "evidence/raw/dc/complete{}.html.gz".format(n)
            write(self.root/snapshot_id,gzip.compress(body,mtime=0))
            write(self.root/capture_id,json.dumps({"jurisdiction":"dc","category":category,"requested_url":"https://agency.gov/{}".format(path),"final_url":"https://agency.gov/{}".format(path),"redirect_chain":[],"http_status":200,"page_title":"{} verified agency page {}".format(category,n),"h1":"{} verified page {}".format(category,n),"links":[{"text":"{} public service directory entry".format(category),"url":"/service","scope":"main"}],"headings":[{"level":1,"text":"{} verified page {}".format(category,n),"scope":"main"}],"decoded_charset":"utf-8","response_snapshot":snapshot_id,"captured_at_utc":"2026-12-18T12:00:00Z","capture_status":"captured","response_sha256":hashlib.sha256(body).hexdigest()}))
            rows.append("| {} | {} verified agency page {} | https://agency.gov/{} | 2026-12-18 | {} public service directory entry.; single-service | verified | {} |".format(category,category,n,path,category,capture_id))
        (pack/"inventory-log.md").write_text("\n".join(rows)+"\n",encoding="utf-8")
        (pack/"commercial-services-inventory.md").write_text("## Category summary\n\n| Category | Verified independent providers | Classification |\n|---|---:|---|\n| Tax | 0 | below-threshold-with-count: 0 |\n\n## Provider evidence log\n\n| Category | Provider | Parent | Page title | URL | Access date | Service evidence | Status |\n|---|---|---|---|---|---|---|---|\n",encoding="utf-8")
        topic="# Verified Topic\n\n## Authorities\nAgency.\n\n## Scope\n"+"Verified process guidance. "*14+"\n\n## Official deep links\nhttps://agency.gov/a https://agency.gov/b https://agency.gov/c\n\n## Forms\nRefer to current official pages.\n\n## Search terms\nService guidance.\n\n## Known pitfalls\nCheck applicable facts.\n\n## Recommended second-source type\nStatute and official agency instructions.\n"
        (pack/"topic.md").write_text(topic,encoding="utf-8")
        (self.root/"references/catalogs/dc.md").write_text("| Category | Topic/service | Lead authority | Reference files | Coverage |\n|---|---|---|---|---|\n| Business | Entity process | District agency | `states/dc/topic.md` | 专题级 |\n| Tax | Filing routes | Tax agency | `states/dc/topic.md` | 导航级 |\n",encoding="utf-8")
        write(self.root/"evals/states/dc.md","Complete-pack eval.\n")
        self.assertEqual(self.run_validation()[0],0,self.run_validation()[1])

    def test_complete_requires_attestation(self):
        p=self.root/"references/states/dc/profile.md"; p.write_text(p.read_text(encoding="utf-8").replace("pack_status: scaffold","pack_status: complete")); self.assert_error("completion_attestation")

    def test_complete_uncovered_topic_rejected(self):
        promote_to_routing(self.root); p=self.root/"references/states/dc/profile.md"; p.write_text(p.read_text(encoding="utf-8").replace("pack_status: routing","pack_status: complete").replace("special_regimes: []","special_regimes: []\ncompletion_attestation:\n  reviewer: R\n  review_date: 2026-12-18\n  evidence_commit: abc\n")); p2=self.root/"references/jurisdictions.yaml"; p2.write_text(p2.read_text().replace("pack_status: routing","pack_status: complete")); self.assert_error("uncovered topics")

    def test_research_eval_required(self):
        promote_to_routing(self.root); (self.root/"evals/states/dc.md").unlink(); self.assert_error("needs evals file")

    def test_scaffold_eval_forbidden(self):
        write(self.root/"evals/states/dc.md","scaffold eval\n"); self.assert_error("must not have evals")

    def test_nested_hardcoded_date_rejected_despite_line_keyword(self):
        p=self.root/"references/states/dc/nested/topic.md"; write(p,"Deadline is 2027-03-01; accessed on 2026-12-18.\n"); self.assert_error("hard-coded amount/rate/date")

    def test_observed_block_requires_source_date(self):
        p=self.root/"references/states/dc/topic.md"; write(p,"<!-- observed -->\nRate is 4%.\n<!-- /observed -->\n"); self.assert_error("observed block header needs")

    def test_registry_51_and_dc_unique_district_positive(self): self.assertEqual(self.run_validation()[0],0,self.run_validation()[1])

    def test_fake_complete_ga_bundle_rejected(self):
        promote_to_routing(self.root)
        refs=self.root/"references"; oldpack=refs/"states/dc"; newpack=refs/"states/ga"; oldpack.rename(newpack)
        oldcat=refs/"catalogs/dc.md"; newcat=refs/"catalogs/ga.md"; oldcat.rename(newcat)
        newcat.write_text(newcat.read_text(encoding="utf-8").replace("states/dc/","states/ga/"),encoding="utf-8")
        (self.root/"evals/states/dc.md").rename(self.root/"evals/states/ga.md")
        prof=newpack/"profile.md"; text=prof.read_text(encoding="utf-8").replace("jurisdiction: dc","jurisdiction: ga").replace("jurisdiction_type: district","jurisdiction_type: state").replace("pack_status: routing","pack_status: complete").replace("special_regimes: []","special_regimes: []\ncompletion_attestation:\n  reviewer: Self\n  review_date: 2026-12-18\n  evidence_commit: self-declared"); prof.write_text(text,encoding="utf-8")
        src=newpack/"sources.md"; src.write_text("| Domain | Authority type | Entry URL | Why official |\n|---|---|---|---|\n| blog.com | legal-text | https://blog.com/ | exception: self-declared source. |\n",encoding="utf-8")
        census=newpack/"commercial-services-inventory.md"; body=census.read_text(encoding="utf-8").replace("| Tax | 0 | below-threshold-with-count: 0 |","| Tax | 1 | below-threshold-with-count: 1 |",1); body += "| Tax | Fictional Provider | Fictional Parent | Fake service page | https://fictional-provider.example/ | 2026-12-18 | Claims to provide registrations. | verified |\n"; census.write_text(body,encoding="utf-8")
        (newpack/"overview.md").write_text("# Overview\n\nPlaceholder only.\n",encoding="utf-8")
        self.assert_error("commercial provider URL")

    def test_source_whitelist_valid_official_table_positive(self):
        promote_to_routing(self.root); self.assertEqual(self.run_validation()[0],0,self.run_validation()[1])

    def test_inventory_title_placeholder_rejected(self):
        promote_to_routing(self.root); p=self.root/"references/states/dc/inventory-log.md"; p.write_text(p.read_text(encoding="utf-8").replace("Agency department page 0","Official service 0")); self.assert_error("placeholder")

    def test_commercial_malformed_table_rejected(self):
        p=self.root/"references/states/dc/commercial-services-inventory.md"; p.write_text(p.read_text(encoding="utf-8").replace("| Category | Provider | Parent | Page title | URL | Access date | Service evidence | Status |","| Category | Provider | Parent | Page title | URL | Access date | Status |")); self.assert_error("commercial inventory schema error")

    def test_commercial_duplicate_parent_rejected(self):
        promote_to_routing(self.root); p=self.root/"references/states/dc/commercial-services-inventory.md"; body=p.read_text(encoding="utf-8"); body=body.replace("| Tax | 0 | below-threshold-with-count: 0 |","| Tax | 2 | below-threshold-with-count: 2 |",1); body += "| Tax | Brand One | Shared Parent | Provider service page | https://providerone.com/tax | 2026-12-18 | Offers registration services. | verified |\n| Tax | Brand Two | Shared Parent | Provider service page | https://providertwo.com/tax | 2026-12-18 | Offers registration services. | verified |\n"; p.write_text(body,encoding="utf-8"); self.assert_error("duplicate parent brand")

    def test_profile_variant_cannot_escape_pack(self):
        p=self.root/"references/states/dc/profile.md"; p.write_text(p.read_text(encoding="utf-8").replace("local_layer: null","local_layer: ../outside.md")); self.assert_error("escapes pack")

    def test_observed_block_valid_positive(self):
        p=self.root/"references/states/dc/overview.md"; p.write_text(p.read_text(encoding="utf-8")+"\n<!-- observed: source=https://agency.gov/page; access_date=2026-12-18 -->\nObserved rate 4 percent.\n<!-- /observed -->\n"); self.assertEqual(self.run_validation()[0],0,self.run_validation()[1])

    def test_invalid_observed_date_rejected(self):
        p=self.root/"references/states/dc/overview.md"; p.write_text(p.read_text(encoding="utf-8")+"\n<!-- observed: source=https://agency.gov/page; access_date=2026-99-99 -->\nObserved rate 4%.\n<!-- /observed -->\n"); self.assert_error("observed access_date is invalid")

    def test_access_date_column_valid_positive(self):
        promote_to_routing(self.root); self.assertEqual(self.run_validation()[0],0,self.run_validation()[1])

    def test_topic_link_count_requires_distinct_urls(self):
        promote_to_routing(self.root); p=self.root/"references/catalogs/dc.md"; p.write_text(p.read_text(encoding="utf-8").replace("导航级","专题级")); topic=self.root/"references/states/dc/topic.md"; topic.write_text(topic.read_text(encoding="utf-8").replace("https://agency.gov/b https://agency.gov/c","https://agency.gov/a https://agency.gov/a")); self.assert_error("links")

    def test_research_catalog_must_have_rows(self):
        promote_to_routing(self.root); prof=self.root/"references/states/dc/profile.md"; prof.write_text(prof.read_text(encoding="utf-8").replace("pack_status: routing","pack_status: research")); reg=self.root/"references/jurisdictions.yaml"; reg.write_text(reg.read_text(encoding="utf-8").replace("pack_status: routing","pack_status: research")); cat=self.root/"references/catalogs/dc.md"; cat.write_text("| Category | Topic/service | Lead authority | Reference files | Coverage |\n|---|---|---|---|---|\n"); self.assert_error("research catalog requires topic rows")

    def test_profile_optional_leak_terms_positive(self):
        p=self.root/"references/states/dc/profile.md"; p.write_text(p.read_text(encoding="utf-8").replace("leak_terms: []\n", "")); self.assertEqual(self.run_validation()[0],0,self.run_validation()[1])

    def test_hardcoded_amount_with_trailing_access_keyword_rejected(self):
        p=self.root/"references/states/dc/nested/facts.md"; write(p,"The tax is 7 percent, accessed on the official page.\n"); self.assert_error("hard-coded amount/rate/date")

    def test_shared_file_jurisdiction_name_leak_rejected(self):
        write(self.root/"references/answer-template.md","See New York tax rules.\n"); self.assert_error("reserved ny leak terms")

    def test_shared_file_profile_leak_term_rejected(self):
        prof=self.root/"references/states/dc/profile.md"; prof.write_text(prof.read_text(encoding="utf-8").replace("leak_terms: []","leak_terms: [FixtureSecret]")); write(self.root/"references/topic-map.md","FixtureSecret\n"); self.assert_error("jurisdiction leak term fixturesecret")

    def test_complete_transition_requires_new_attestation(self):
        prof=self.root/"references/states/dc/profile.md"; prof.write_text(prof.read_text(encoding="utf-8").replace("special_regimes: []","special_regimes: []\ncompletion_attestation:\n  reviewer: Reviewer\n  review_date: 2026-12-18\n  evidence_commit: unchanged")); env={**os.environ,"GIT_AUTHOR_NAME":"Fixture","GIT_AUTHOR_EMAIL":"fixture@example.invalid","GIT_COMMITTER_NAME":"Fixture","GIT_COMMITTER_EMAIL":"fixture@example.invalid","PYTHONUTF8":"1"}
        subprocess.run(["git","init","-q"],cwd=self.root,check=True,env=env); subprocess.run(["git","config","core.autocrlf","false"],cwd=self.root,check=True,env=env); subprocess.run(["git","add","."],cwd=self.root,check=True,env=env); subprocess.run(["git","-c","user.name=Fixture","-c","user.email=fixture@example.invalid","commit","-qm","baseline"],cwd=self.root,check=True,env=env)
        prof.write_text(prof.read_text(encoding="utf-8").replace("pack_status: scaffold","pack_status: complete")); reg=self.root/"references/jurisdictions.yaml"; reg.write_text(reg.read_text(encoding="utf-8").replace("pack_status: scaffold","pack_status: complete")); result=subprocess.run([sys.executable,str(VALIDATOR),"--root",str(self.root),"--previous-ref","HEAD"],cwd=self.root,capture_output=True,text=True,env=env); output=result.stdout+result.stderr; self.assertNotEqual(result.returncode,0,output); self.assertIn("complete transition must change completion_attestation",output.lower()); self.assertNotIn("traceback",output.lower())

    def test_scaffold_command_create(self):
        base=self.root; p=base/"references/jurisdictions.yaml"; p.write_text(p.read_text(encoding="utf-8").replace("id: dc\n    name: FixtureDC\n    type: district\n    pack_status: scaffold","id: zz\n    name: FixtureZZ\n    type: state\n    pack_status: scaffold"))
        result=subprocess.run([sys.executable,str(base/"scripts/scaffold-state.py"),"--state","zz"],cwd=base,capture_output=True,text=True); self.assertEqual(result.returncode,0,result.stdout+result.stderr); self.assertTrue((base/"references/states/zz/profile.md").is_file())

    def test_scaffold_command_refuses_overwrite(self):
        result=subprocess.run([sys.executable,str(self.root/"scripts/scaffold-state.py"),"--state","dc"],cwd=self.root,capture_output=True,text=True); self.assertNotEqual(result.returncode,0); self.assertIn("refusing",(result.stdout+result.stderr).lower())

    def test_scaffold_command_unknown_id(self):
        result=subprocess.run([sys.executable,str(self.root/"scripts/scaffold-state.py"),"--state","zz"],cwd=self.root,capture_output=True,text=True); self.assertNotEqual(result.returncode,0); self.assertIn("unknown",(result.stdout+result.stderr).lower())

    def test_scaffold_command_non_scaffold_status(self):
        p=self.root/"references/jurisdictions.yaml"; p.write_text(p.read_text(encoding="utf-8").replace("pack_status: scaffold\n    min_inventory_rows","pack_status: routing\n    min_inventory_rows")); result=subprocess.run([sys.executable,str(self.root/"scripts/scaffold-state.py"),"--state","dc"],cwd=self.root,capture_output=True,text=True); self.assertNotEqual(result.returncode,0); self.assertIn("not scaffold",(result.stdout+result.stderr).lower())

if __name__=="__main__": unittest.main()
