import importlib.util
import gzip
import json
import subprocess
import sys
import ssl
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("capture_evidence", ROOT / "scripts" / "capture-evidence.py")
capture_module = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(capture_module)
CONSTANTS_SPEC = importlib.util.spec_from_file_location("evidence_constants", ROOT / "scripts" / "evidence_constants.py")
evidence_constants = importlib.util.module_from_spec(CONSTANTS_SPEC)
CONSTANTS_SPEC.loader.exec_module(evidence_constants)


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/robots.txt":
            status = getattr(self.server, "robots_status", 200)
            body = b"User-agent: *\nAllow: /\n"
            self.send_response(status)
            self.send_header("Content-Type", "text/plain")
        elif self.path == "/cdn-header":
            body = b'<html><head><title>Normal CDN page</title></head><body><main><h2>Services</h2><a href="/one">Public service directory</a></main></body></html>'
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Server", "cloudflare")
            self.send_header("Via", "AkamaiGHost")
        elif self.path == "/challenge-word":
            body = b'<html><head><title>Challenge response services</title></head><body><div><h2>How to challenge an assessment</h2><a href="/one">Public service directory</a><a href="/two">Business filing services</a></div></body></html>'
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
        elif self.path == "/div-layout":
            body = b'<html><head><title>Div layout</title></head><body><header><a href="/header">Header link</a></header><div><h2>Business Services</h2><a href="/service">Public service directory</a></div><footer><a href="/footer">Footer link</a></footer></body></html>'
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
        elif self.path == "/windows-1252":
            body = '<html><head><meta charset="windows-1252"><title>Café Services</title></head><body><h2>Business Services</h2><a href="/service">Public service directory</a></body></html>'.encode("windows-1252")
            self.send_response(200)
            self.send_header("Content-Type", "text/html")
        elif self.path == "/empty":
            body = b"<html><head></head><body><div></div></body></html>"
            self.send_response(200)
            self.send_header("Content-Type", "text/html")
        elif self.path == "/missing-href":
            body = b'<html><body><div><h2>Services</h2><a href>Directory item</a><a href="/ok">Valid item</a></div></body></html>'
            self.send_response(200)
            self.send_header("Content-Type", "text/html")
        elif self.path == "/blocked":
            body = b"<html><title>Denied</title><body>Access Denied. Reference # 123</body></html>"
            self.send_response(403)
            self.send_header("Content-Type", "text/html")
        elif self.path == "/redirect":
            self.send_response(302)
            self.send_header("Location", "/page")
            self.end_headers()
            return
        else:
            body = b'<!doctype html><html><head><title>Agency services</title><meta name="description" content="Official service portal"></head><body><main><h1>Services</h1><a href="/tax">Tax registration</a><nav><h2>Business filing</h2><a href="/forms">Business filing</a></nav></main></body></html>'
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        if self.path != "/redirect":
            self.wfile.write(body)

    def log_message(self, *_args):
        pass


class FakeResponse:
    status = 200
    headers = {"Content-Type": "text/html"}

    def read(self):
        return b"<html><title>TLS fallback page</title><main><h1>Fallback</h1></main></html>"

    def geturl(self):
        return "https://agency.gov/page"

    def getcode(self):
        return self.status


class CaptureEvidenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.base = "http://127.0.0.1:{}".format(cls.server.server_port)

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.thread.join()
        cls.server.server_close()

    def setUp(self):
        capture_module._LAST_REQUEST.clear()
        capture_module._ROBOTS_CACHE.clear()
        self.interval = capture_module.MIN_SITE_INTERVAL
        capture_module.MIN_SITE_INTERVAL = 0
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)

    def tearDown(self):
        capture_module.MIN_SITE_INTERVAL = self.interval
        self.temp.cleanup()

    def test_normal_page_extracts_required_fields_and_hash(self):
        item = capture_module.capture(self.base + "/page", "dc", "tax", self.root, sleep_fn=lambda _seconds: None)
        self.assertEqual(item["capture_status"], "captured")
        self.assertEqual(item["page_title"], "Agency services")
        self.assertEqual(item["h1"], "Services")
        self.assertEqual(item["meta_description"], "Official service portal")
        self.assertIn({"text": "Tax registration", "url": "/tax", "scope": "main"}, item["links"])
        self.assertEqual(len(item["response_sha256"]), 64)
        self.assertTrue((self.root / item["capture_id"]).is_file())
        snapshot = self.root / item["response_snapshot"]
        self.assertEqual(gzip.decompress(snapshot.read_bytes())[:15], b'<!doctype html>')
        self.assertEqual(item["decoded_charset"], "utf-8")

    def test_redirect_chain_is_recorded(self):
        item = capture_module.capture(self.base + "/redirect", "dc", "tax", self.root, sleep_fn=lambda _seconds: None)
        self.assertEqual(item["final_url"], self.base + "/page")
        self.assertEqual(item["redirect_chain"][0]["status"], 302)

    def test_403_challenge_is_blocked(self):
        item = capture_module.capture(self.base + "/blocked", "dc", "tax", self.root, sleep_fn=lambda _seconds: None)
        self.assertEqual(item["capture_status"], "blocked")
        self.assertEqual(item["http_status"], 403)
        self.assertTrue(item["block_signals"])

    def test_cdn_headers_do_not_block_normal_page(self):
        item = capture_module.capture(self.base + "/cdn-header", "dc", "tax", self.root, sleep_fn=lambda _seconds: None)
        self.assertEqual(item["capture_status"], "captured")

    def test_generic_challenge_word_does_not_block_normal_page(self):
        item = capture_module.capture(self.base + "/challenge-word", "dc", "tax", self.root, sleep_fn=lambda _seconds: None)
        self.assertEqual(item["capture_status"], "captured")

    def test_category_relevance_rejects_governor_for_tax_and_accepts_tax_page(self):
        governor = {"page_title": "Latest News | Office of the Governor", "h1": "Latest News", "links": [{"text": "Contact the Governor"}], "headings": []}
        tax_page = {"page_title": "Department of Revenue Tax Services", "h1": "Tax Services", "links": [], "headings": []}
        self.assertFalse(evidence_constants.relevant_to_category(governor, "tax"))
        self.assertTrue(evidence_constants.relevant_to_category(tax_page, "tax"))

    def test_category_keyword_sets_have_at_least_six_terms(self):
        self.assertTrue(all(len(terms) >= 6 for terms in evidence_constants.CATEGORY_KEYWORDS.values()))

    def test_div_layout_falls_back_and_extracts_h2(self):
        item = capture_module.capture(self.base + "/div-layout", "dc", "tax", self.root, sleep_fn=lambda _seconds: None)
        self.assertEqual(item["capture_status"], "captured")
        self.assertEqual(item["headings"], [{"level": 2, "text": "Business Services", "scope": "body"}])
        self.assertEqual(item["links"], [{"text": "Public service directory", "url": "/service", "scope": "body"}])

    def test_windows_1252_meta_charset_decodes_title(self):
        item = capture_module.capture(self.base + "/windows-1252", "dc", "tax", self.root, sleep_fn=lambda _seconds: None)
        self.assertEqual(item["page_title"], "Café Services")
        self.assertEqual(item["decoded_charset"], "windows-1252")

    def test_empty_html_is_no_content(self):
        item = capture_module.capture(self.base + "/empty", "dc", "tax", self.root, sleep_fn=lambda _seconds: None)
        self.assertEqual(item["capture_status"], "no-content")
        self.assertIn("JavaScript", item["error"])

    def test_missing_href_does_not_crash_parser_or_batch(self):
        item = capture_module.capture(self.base + "/missing-href", "dc", "tax", self.root, sleep_fn=lambda _seconds: None)
        self.assertEqual(item["capture_status"], "captured")
        self.assertIn("Directory item", [link["text"] for link in item["links"]])

    def test_robots_403_is_unrestricted(self):
        server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        server.robots_status = 403
        thread = threading.Thread(target=server.serve_forever, daemon=True); thread.start()
        try:
            url = "http://127.0.0.1:{}/page".format(server.server_port)
            item = capture_module.capture(url, "dc", "tax", self.root, sleep_fn=lambda _seconds: None)
            self.assertEqual(item["capture_status"], "captured")
            self.assertIn("unrestricted (HTTP 403)", item["robots_status"])
        finally:
            server.shutdown(); thread.join(); server.server_close()

    def test_cached_robots_4xx_keeps_observed_status(self):
        server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        server.robots_status = 403
        thread = threading.Thread(target=server.serve_forever, daemon=True); thread.start()
        try:
            first = "http://127.0.0.1:{}/page".format(server.server_port)
            second = "http://127.0.0.1:{}/other".format(server.server_port)
            first_item = capture_module.capture(first, "dc", "tax", self.root, sleep_fn=lambda _seconds: None)
            second_item = capture_module.capture(second, "dc", "tax", self.root, sleep_fn=lambda _seconds: None)
            self.assertIn("unrestricted (HTTP 403)", first_item["robots_status"])
            self.assertIn("unrestricted (HTTP 403)", second_item["robots_status"])
        finally:
            server.shutdown(); thread.join(); server.server_close()

    def test_robots_500_blocks_capture(self):
        server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        server.robots_status = 500
        thread = threading.Thread(target=server.serve_forever, daemon=True); thread.start()
        try:
            url = "http://127.0.0.1:{}/page".format(server.server_port)
            item = capture_module.capture(url, "dc", "tax", self.root, sleep_fn=lambda _seconds: None)
            self.assertEqual(item["capture_status"], "blocked")
            self.assertIn("HTTP 500", item["robots_status"])
        finally:
            server.shutdown(); thread.join(); server.server_close()

    def test_tls_error_retries_once_with_downgrade_and_keeps_verification(self):
        calls = []

        class Opener:
            def __init__(self, fallback):
                self.fallback = fallback

            def open(self, _request, timeout=None):
                calls.append((self.fallback, timeout))
                if len(calls) == 1:
                    raise ssl.SSLError("protocol version")
                return FakeResponse()

        with mock.patch.object(capture_module, "robots_allowed", return_value=(True, "fixture permits")):
            item = capture_module.capture(
                "https://agency.gov/page", "dc", "tax", self.root,
                sleep_fn=lambda _seconds: None,
                opener_factory=lambda _redirects, fallback=False: Opener(fallback),
            )
        self.assertEqual(len(calls), 2)
        self.assertTrue(calls[1][0])
        self.assertIn("certificate verification remains enabled", item["tls_retry"])
        self.assertEqual(item["capture_status"], "captured")

    def test_batch_parser_requires_three_tab_fields(self):
        path = self.root / "urls.txt"
        path.write_text("dc\ttax\thttps://agency.gov/page\n", encoding="utf-8")
        self.assertEqual(capture_module.parse_batch(path)[0][0], "dc")

    def test_cli_writes_evidence_and_summary(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "capture-evidence.py"), self.base + "/page", "--state", "dc", "--category", "tax", "--root", str(self.root)],
            capture_output=True, text=True, encoding="utf-8",
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("jurisdiction\tcategory\tstatus\thttp\ttitle\tcapture_id", result.stdout)
        self.assertIn("captured", result.stdout)

    def test_ingest_outputs_unverified_candidates_with_captured_choices(self):
        capture_module.capture(self.base + "/page", "dc", "tax", self.root, sleep_fn=lambda _seconds: None)
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "ingest-captures.py"), "--state", "dc", "--root", str(self.root)],
            capture_output=True, text=True, encoding="utf-8",
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        candidate = self.root / "evidence/candidates/dc/inventory-candidates.md"
        text = candidate.read_text(encoding="utf-8")
        self.assertIn("unverified", text)
        self.assertIn("Tax registration", text)
        self.assertIn("|  | unverified |", text)


if __name__ == "__main__":
    unittest.main()
