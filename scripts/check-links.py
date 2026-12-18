from __future__ import annotations

import re
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class TitleParser(HTMLParser):
    def __init__(self):
        super().__init__(); self.in_title = False; self.parts = []
    def handle_starttag(self, tag, attrs):
        self.in_title = tag.lower() == "title"
    def handle_endtag(self, tag):
        if tag.lower() == "title": self.in_title = False
    def handle_data(self, data):
        if self.in_title: self.parts.append(data)

def main():
    report = []
    for log in sorted((ROOT / "references" / "states").glob("*/inventory-log.md")):
        if "Status: scaffold" in log.read_text(encoding="utf-8-sig"): continue
        for line in log.read_text(encoding="utf-8-sig").splitlines():
            match = re.search(r"\|\s*[^|]+\|\s*([^|]+)\|\s*(https://[^|\s]+)\s*\|", line)
            if not match: continue
            expected, url = match.groups(); status = "error"; actual = ""
            title_match = "unavailable"
            try:
                request = urllib.request.Request(url, headers={"User-Agent": "us-state-tax-advisor-link-check/1"})
                with urllib.request.urlopen(request, timeout=20) as response:
                    status = str(response.status); parser = TitleParser(); parser.feed(response.read(300000).decode("utf-8", "replace")); actual = " ".join("".join(parser.parts).split())
                    title_match = "yes" if expected.strip().casefold() == actual.casefold() else "no"
            except Exception as exc: status = f"error: {exc}"
            report.append(f"{log.parent.name}\t{status}\ttitle_match={title_match}\texpected={expected.strip()}\tactual={actual}\t{url}")
    print("jurisdiction\tstatus\ttitle\texpected\tactual\turl")
    print("\n".join(report) if report else "No non-scaffold inventory links recorded.")
    return 0

if __name__ == "__main__": raise SystemExit(main())
