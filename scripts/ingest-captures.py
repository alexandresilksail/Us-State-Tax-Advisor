from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def markdown_cell(value):
    return str(value).replace("|", "\\|").replace("\n", " ").strip()


def collect(root, sid):
    raw = root / "evidence" / "raw" / sid
    if not raw.is_dir():
        raise ValueError("no captures found for {}".format(sid))
    rows = []
    for path in sorted(raw.glob("*.json")):
        item = json.loads(path.read_text(encoding="utf-8"))
        links = [entry.get("text", "") for entry in item.get("links", []) if isinstance(entry, dict) and entry.get("text")]
        headings = [entry.get("text", "") for entry in item.get("headings", []) if isinstance(entry, dict) and entry.get("text")]
        rows.append((path, item, links, headings))
    return rows


def render(sid, rows, root):
    lines = [
        "# Inventory candidates for {}".format(sid),
        "",
        "Generated from captured JSON only. Review each page and select service items from the captured link and heading list before transferring a row into inventory-log.md. Captures remain unverified until reviewed.",
        "",
        "| Category | Page title | URL | Access date | Services observed | Evidence status | Capture ID |",
        "|---|---|---|---|---|---|---|",
    ]
    for path, item, links, headings in rows:
        captured_at = item.get("captured_at_utc", "")
        access_date = captured_at[:10] if len(captured_at) >= 10 else ""
        capture_id = path.relative_to(root).as_posix()
        lines.append("| {} | {} | {} | {} |  | unverified | {} |".format(
            markdown_cell(item.get("category", "")), markdown_cell(item.get("page_title", "")),
            markdown_cell(item.get("final_url", "")), access_date, capture_id,
        ))
        lines.extend(["", "### Captured text choices", ""])
        choices = list(dict.fromkeys(links + headings + ([item.get("h1", "")] if item.get("h1") else [])))
        lines.extend("- {}".format(markdown_cell(choice)) for choice in choices)
        if not choices:
            lines.append("- No link or heading text was captured.")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description="Create inventory-log candidate rows from captured page JSON.")
    parser.add_argument("--state", required=True)
    parser.add_argument("--root", type=Path, default=ROOT, help=argparse.SUPPRESS)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args(argv)
    try:
        rows = collect(args.root.resolve(), args.state)
        output = args.output or args.root / "evidence" / "candidates" / args.state / "inventory-candidates.md"
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(render(args.state, rows, args.root.resolve()), encoding="utf-8")
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print("Capture ingestion failed: {}".format(exc), file=sys.stderr)
        return 1
    print("Wrote {} candidate rows to {}".format(len(rows), output))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
