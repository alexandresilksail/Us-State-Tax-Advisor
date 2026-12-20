from __future__ import annotations

import argparse
import hashlib
import json
import re
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import urllib.robotparser
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path

USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
BLOCKED_STATUS = {403, 429, 503}
CHALLENGE_MARKERS = ("cloudflare", "imperva", "akamai", "perimeterx", "captcha", "challenge")
MAX_RETRIES = 2
MIN_SITE_INTERVAL = 2.0
_LAST_REQUEST = {}
_ROBOTS_CACHE = {}


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title_parts = []
        self.h1_parts = []
        self.meta_description = ""
        self.links = []
        self.headings = []
        self._title = False
        self._h1 = False
        self._region_stack = []
        self._link = None
        self._heading = None

    @property
    def in_content(self):
        return bool(self._region_stack)

    def handle_starttag(self, tag, attrs):
        tag = tag.lower()
        attrs = dict(attrs)
        if tag in ("main", "article", "nav"):
            self._region_stack.append(tag)
        if tag == "title":
            self._title = True
        if tag == "h1":
            self._h1 = True
        if tag == "meta" and attrs.get("name", "").lower() == "description":
            self.meta_description = attrs.get("content", "").strip()
        if self.in_content and tag == "a":
            self._link = {"text_parts": [], "url": attrs.get("href", "").strip()}
        if self.in_content and tag == "h1":
            self._heading = {"level": int(tag[1]), "text_parts": []}

    def handle_endtag(self, tag):
        tag = tag.lower()
        if tag == "title":
            self._title = False
        if tag == "h1":
            self._h1 = False
        if tag == "a" and self._link is not None:
            text = clean(" ".join(self._link["text_parts"]))
            href = self._link["url"]
            if text:
                item = {"text": text, "url": href}
                if item not in self.links:
                    self.links.append(item)
            self._link = None
        if re.fullmatch(r"h[1-6]", tag) and self._heading is not None:
            text = clean(" ".join(self._heading["text_parts"]))
            item = {"level": self._heading["level"], "text": text}
            if text and item not in self.headings:
                self.headings.append(item)
            self._heading = None
        if tag in ("main", "article", "nav"):
            for index in range(len(self._region_stack) - 1, -1, -1):
                if self._region_stack[index] == tag:
                    del self._region_stack[index:]
                    break

    def handle_data(self, data):
        if self._title:
            self.title_parts.append(data)
        if self._h1:
            self.h1_parts.append(data)
        if self._link is not None:
            self._link["text_parts"].append(data)
        if self._heading is not None:
            self._heading["text_parts"].append(data)

    def result(self):
        return {
            "page_title": clean(" ".join(self.title_parts)),
            "h1": clean(" ".join(self.h1_parts)),
            "meta_description": self.meta_description,
            "links": self.links,
            "headings": self.headings,
        }


def clean(value):
    return " ".join(value.split())


class RedirectRecorder(urllib.request.HTTPRedirectHandler):
    def __init__(self, timeout=20, sleep_fn=time.sleep):
        super().__init__()
        self.chain = []
        self.timeout = timeout
        self.sleep_fn = sleep_fn

    def redirect_request(self, request, fp, code, message, headers, newurl):
        rate_limit(newurl, self.sleep_fn)
        allowed, _ = robots_allowed(newurl, self.timeout, self.sleep_fn)
        if not allowed:
            raise urllib.error.URLError("robots.txt blocks redirect target")
        self.chain.append({"from": request.full_url, "status": int(code), "to": newurl})
        return super().redirect_request(request, fp, code, message, headers, newurl)


def site_key(url):
    parsed = urllib.parse.urlparse(url)
    return parsed.scheme.lower(), (parsed.hostname or "").lower()


def rate_limit(url, sleep_fn=time.sleep):
    key = site_key(url)
    elapsed = time.monotonic() - _LAST_REQUEST.get(key, 0)
    if key in _LAST_REQUEST and elapsed < MIN_SITE_INTERVAL:
        sleep_fn(MIN_SITE_INTERVAL - elapsed)
    _LAST_REQUEST[key] = time.monotonic()


def make_opener(redirects, downgraded=False):
    handlers = [redirects]
    if downgraded:
        context = ssl.create_default_context()
        context.minimum_version = ssl.TLSVersion.TLSv1
        handlers.append(urllib.request.HTTPSHandler(context=context))
    return urllib.request.build_opener(*handlers)


def open_once(url, redirects, downgraded=False, timeout=20, sleep_fn=time.sleep):
    rate_limit(url, sleep_fn)
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8"})
    return make_opener(redirects, downgraded).open(request, timeout=timeout)


def read_response(response):
    status = int(getattr(response, "status", response.getcode()))
    headers = getattr(response, "headers", {})
    body = response.read()
    return status, headers, body, response.geturl()


def robots_allowed(url, timeout, sleep_fn):
    parsed = urllib.parse.urlparse(url)
    robots_url = urllib.parse.urlunparse((parsed.scheme, parsed.netloc, "/robots.txt", "", "", ""))
    cache_key = (parsed.scheme, parsed.netloc)
    if cache_key in _ROBOTS_CACHE:
        parser = _ROBOTS_CACHE[cache_key]
        return (True, "robots.txt absent (HTTP 404)") if parser is None else (parser.can_fetch(USER_AGENT, url), "robots.txt cached policy")
    redirects = RedirectRecorder(timeout, sleep_fn)
    try:
        response = open_once(robots_url, redirects, timeout=timeout, sleep_fn=sleep_fn)
        status, _, body, _ = read_response(response)
        if status >= 400:
            return False, "robots.txt unavailable with HTTP {}".format(status)
        parser = urllib.robotparser.RobotFileParser()
        parser.set_url(robots_url)
        parser.parse(body.decode("utf-8", "replace").splitlines())
        _ROBOTS_CACHE[cache_key] = parser
        if not parser.can_fetch(USER_AGENT, url):
            return False, "robots.txt disallows this path"
        return True, "robots.txt permits this path"
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            _ROBOTS_CACHE[cache_key] = None
            return True, "robots.txt absent (HTTP 404)"
        return False, "robots.txt unavailable with HTTP {}".format(exc.code)
    except Exception as exc:
        return False, "robots.txt could not be checked: {}".format(type(exc).__name__)


def challenge_reason(status, headers, body):
    if status in BLOCKED_STATUS:
        return "HTTP {}".format(status)
    header_text = " ".join("{} {}".format(key, value) for key, value in headers.items()).lower()
    raw_text = body.decode("utf-8", "replace")
    visible_text = re.sub(r"<script\b[^>]*>.*?</script\s*>", " ", raw_text, flags=re.I | re.S)
    visible_text = re.sub(r"<style\b[^>]*>.*?</style\s*>", " ", visible_text, flags=re.I | re.S)
    visible_text = re.sub(r"<noscript\b[^>]*>.*?</noscript\s*>", " ", visible_text, flags=re.I | re.S)
    text = re.sub(r"<[^>]+>", " ", visible_text).lower()
    for marker in CHALLENGE_MARKERS:
        if marker in header_text or marker in text:
            return "anti-bot marker: {}".format(marker)
    if len(body) < 2048 and re.search(r"captcha|challenge", text, re.I):
        return "short captcha/challenge page"
    return ""


def capture(url, sid, category, root, timeout=20, sleep_fn=time.sleep, opener_factory=make_opener):
    _ROBOTS_CACHE.clear()
    captured_at = datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
    base = {
        "jurisdiction": sid,
        "category": category,
        "requested_url": url,
        "final_url": url,
        "redirect_chain": [],
        "http_status": None,
        "page_title": "",
        "h1": "",
        "meta_description": "",
        "links": [],
        "headings": [],
        "response_sha256": "",
        "captured_at_utc": captured_at,
        "capture_status": "error",
        "robots_status": "unchecked",
        "tls_retry": "not-needed",
        "error": "",
    }
    allowed, robots_note = robots_allowed(url, timeout, sleep_fn)
    base["robots_status"] = robots_note
    if not allowed:
        base["capture_status"] = "blocked"
        base["error"] = robots_note
        return save_capture(root, sid, base)

    last_error = None
    response_data = None
    total_attempts = 0
    tls_fallback_used = False
    redirects = RedirectRecorder(timeout, sleep_fn)
    while total_attempts <= MAX_RETRIES:
        try:
            total_attempts += 1
            rate_limit(url, sleep_fn)
            request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8"})
            response = opener_factory(redirects, tls_fallback_used).open(request, timeout=timeout)
            response_data = read_response(response)
            break
        except urllib.error.HTTPError as exc:
            response_data = (exc.code, exc.headers or {}, exc.read(), exc.geturl())
            break
        except (ssl.SSLError, urllib.error.URLError) as exc:
            reason = getattr(exc, "reason", exc)
            if isinstance(reason, ssl.SSLError) and not tls_fallback_used:
                tls_fallback_used = True
                base["tls_retry"] = "retried once with TLSv1 minimum; certificate verification remains enabled"
                continue
            last_error = exc
            if total_attempts > MAX_RETRIES:
                break
            sleep_fn(MIN_SITE_INTERVAL)
        except Exception as exc:
            last_error = exc
            if total_attempts > MAX_RETRIES:
                break
            sleep_fn(MIN_SITE_INTERVAL)
    base["redirect_chain"] = redirects.chain
    if response_data is None:
        base["error"] = "{}: {}".format(type(last_error).__name__, last_error) if last_error else "request failed"
        return save_capture(root, sid, base)
    status, headers, body, final_url = response_data
    base.update({"http_status": status, "final_url": final_url, "response_sha256": hashlib.sha256(body).hexdigest()})
    blocked = challenge_reason(status, headers, body)
    if blocked:
        base.update({"capture_status": "blocked", "error": blocked})
    else:
        parser = PageParser()
        content_type = headers.get("Content-Type", "") if hasattr(headers, "get") else ""
        if "html" in content_type.lower() or body.lstrip().startswith((b"<!doctype html", b"<html", b"<HTML")):
            parser.feed(body.decode("utf-8", "replace"))
            base.update(parser.result())
        base["capture_status"] = "captured" if 200 <= status < 400 else "http-error"
    return save_capture(root, sid, base)


def save_capture(root, sid, data):
    digest = data.get("response_sha256") or hashlib.sha256(json.dumps(data, sort_keys=True).encode("utf-8")).hexdigest()
    timestamp = re.sub(r"[^0-9T]", "", data["captured_at_utc"])
    filename = "{}-{}.json".format(timestamp, digest[:8])
    path = root / "evidence" / "raw" / sid / filename
    path.parent.mkdir(parents=True, exist_ok=True)
    data["capture_id"] = path.relative_to(root).as_posix()
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return data


def parse_batch(path):
    items = []
    for number, line in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        fields = line.split("\t")
        if len(fields) != 3:
            raise ValueError("batch line {} must contain jurisdiction ID, category, and URL separated by tabs".format(number))
        items.append(tuple(field.strip() for field in fields))
    return items


def main(argv=None):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description="Capture source-page evidence without treating blocked pages as evidence.")
    parser.add_argument("url", nargs="?", help="Single URL to capture")
    parser.add_argument("--state", help="Jurisdiction ID for a single URL")
    parser.add_argument("--category", help="Evidence category for a single URL")
    parser.add_argument("--batch", type=Path, help="UTF-8 tab-separated jurisdiction, category, URL file")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1], help=argparse.SUPPRESS)
    parser.add_argument("--timeout", type=float, default=20)
    args = parser.parse_args(argv)
    try:
        if args.batch:
            if args.url or args.state or args.category:
                raise ValueError("--batch cannot be combined with a single URL")
            items = parse_batch(args.batch)
        else:
            if not args.url or not args.state or not args.category:
                raise ValueError("single URL mode requires URL, --state, and --category")
            items = [(args.state, args.category, args.url)]
        results = [capture(url, sid, category, args.root.resolve(), args.timeout) for sid, category, url in items]
    except (OSError, ValueError) as exc:
        print("Capture failed: {}".format(exc), file=sys.stderr)
        return 1
    print("jurisdiction\tcategory\tstatus\thttp\ttitle\tcapture_id")
    for item in results:
        print("{}\t{}\t{}\t{}\t{}\t{}".format(item["jurisdiction"], item["category"], item["capture_status"], item["http_status"] or "", item["page_title"].replace("\t", " "), item["capture_id"]))
    return 0 if all(item["capture_status"] in {"captured", "blocked", "http-error"} for item in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
