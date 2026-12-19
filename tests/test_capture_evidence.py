import importlib.util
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


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/robots.txt":
            body = b"User-agent: *\nAllow: /\n"
            self.send_response(200)
            self.send_header("Content-Type", "text/plain")
        elif self.path == "/redirect":
            self.send_response(302)
            self.send_header("Location", "/page")
            self.end_headers()
            return
        elif self.path == "/blocked":
            body = b"<html><title>Attention required</title><body>Cloudflare challenge captcha</body></html>"
            self.send_response(403)
            self.send_header("Content-Type", "text/html")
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
        self.assertIn({"text": "Tax registration", "url": "/tax"}, item["links"])
        self.assertEqual(len(item["response_sha256"]), 64)
        self.assertTrue((self.root / item["capture_id"]).is_file())

    def test_redirect_chain_is_recorded(self):
        item = capture_module.capture(self.base + "/redirect", "dc", "tax", self.root, sleep_fn=lambda _seconds: None)
        self.assertEqual(item["final_url"], self.base + "/page")
        self.assertEqual(item["redirect_chain"][0]["status"], 302)

    def test_403_challenge_is_blocked(self):
        item = capture_module.capture(self.base + "/blocked", "dc", "tax", self.root, sleep_fn=lambda _seconds: None)
        self.assertEqual(item["capture_status"], "blocked")
        self.assertEqual(item["http_status"], 403)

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
