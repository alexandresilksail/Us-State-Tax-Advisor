from __future__ import annotations

import re
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HEADER_NAMES = {"Page title", "URL", "Access date"}


class TitleParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_title = False
        self.parts = []

    def handle_starttag(self, tag, attrs):
        self.in_title = tag.lower() == "title"

    def handle_endtag(self, tag):
        if tag.lower() == "title":
            self.in_title = False

    def handle_data(self, data):
        if self.in_title:
            self.parts.append(data)


def normalize(value):
    return " ".join(value.casefold().split())


def markdown_rows(path):
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    header = None
    separator = None
    for index, line in enumerate(lines):
        if not line.lstrip().startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if HEADER_NAMES.issubset(cells):
            header = cells
            separator = index + 1
            break
    if header is None:
        return [], 0
    rows = []
    for line in lines[separator + 1:]:
        if not line.lstrip().startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) != len(header) or all(set(cell) <= {"-", ":"} for cell in cells):
            continue
        rows.append(dict(zip(header, cells)))
    return rows, len(rows)


def main():
    report = []
    failures = 0
    urls_found = 0
    urls_checked = 0
    for log in sorted((ROOT / "references" / "states").glob("*/inventory-log.md")):
        text = log.read_text(encoding="utf-8-sig")
        if "Status: scaffold" in text:
            continue
        rows, found = markdown_rows(log)
        urls_found += sum(1 for row in rows if row.get("URL", "").strip())
        checked = 0
        if not rows:
            report.append(f"{log.parent.name}\tERROR\tfound=0\tchecked=0\tno parseable evidence table")
            failures += 1
            continue
        state_errors = 0
        for row in rows:
            url = row.get("URL", "").strip()
            if not url.startswith("https://"):
                continue
            checked += 1
            urls_checked += 1
            expected = row.get("Page title", "").strip()
            status = "error"
            actual = ""
            try:
                request = urllib.request.Request(url, headers={"User-Agent": "us-state-tax-advisor-link-check/1"})
                with urllib.request.urlopen(request, timeout=20) as response:
                    status = str(response.status)
                    parser = TitleParser()
                    parser.feed(response.read(300000).decode("utf-8", "replace"))
                    actual = " ".join("".join(parser.parts).split())
                    if normalize(expected) not in normalize(actual):
                        status = f"{status}-TITLE-MISMATCH"
            except Exception as exc:
                status = f"ERROR:{type(exc).__name__}"
            if status.startswith("ERROR") or "TITLE-MISMATCH" in status:
                failures += 1
                state_errors += 1
            report.append(f"{log.parent.name}\t{status}\texpected={expected}\tactual={actual}\t{url}")
        if found != checked:
            failures += 1
            state_errors += 1
            report.append(f"{log.parent.name}\tERROR\trow-count mismatch")
        report.append(f"{log.parent.name}\tSUMMARY\tfound={found}\tchecked={checked}\tfailures={state_errors}")
    print("jurisdiction\tstatus\tfound\tchecked\tdetail")
    print("\n".join(report) if report else "No non-scaffold inventory links recorded.")
    print(f"FAILURES={failures}")
    print(f"URL_COUNTS={urls_found}/{urls_checked}/{failures}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
