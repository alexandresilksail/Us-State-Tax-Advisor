from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from evidence_constants import relevant_categories

CATEGORIES = (
    "business filing",
    "tax",
    "labor/UI/workers comp",
    "industry regulator",
    "charity",
    "business portal",
    "local",
)


def build_report(root: Path, sid: str) -> str:
    raw = root / "evidence" / "raw" / sid
    counts = defaultdict(Counter)
    totals = Counter()
    if raw.is_dir():
        for path in sorted(raw.glob("*.json")):
            item = json.loads(path.read_text(encoding="utf-8"))
            if item.get("superseded_by"):
                continue
            category = str(item.get("category", "unknown"))
            status = str(item.get("capture_status", "unknown"))
            counts[category][status] += 1
            totals[status] += 1
    lines = [
        "# Capture attempt report for {}".format(sid.upper()),
        "",
        "Total captures: {}".format(sum(totals.values())),
        "",
        "| Category | Total | Captured | Blocked | HTTP error | No content | Other |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for category in CATEGORIES:
        status_counts = counts[category]
        total = sum(status_counts.values())
        known = sum(status_counts[key] for key in ("captured", "blocked", "http-error", "no-content"))
        lines.append(
            "| {} | {} | {} | {} | {} | {} | {} |".format(
                category,
                total,
                status_counts["captured"],
                status_counts["blocked"],
                status_counts["http-error"],
                status_counts["no-content"],
                total - known,
            )
        )
    lines.append(
        "| **Total** | {} | {} | {} | {} | {} | {} |".format(
            sum(totals.values()), totals["captured"], totals["blocked"],
            totals["http-error"], totals["no-content"],
            sum(totals.values()) - sum(totals[k] for k in ("captured", "blocked", "http-error", "no-content")),
        )
    )
    return "\n".join(lines) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description="Report evidence capture attempts by category and status.")
    parser.add_argument("--state", required=True)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1], help=argparse.SUPPRESS)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args(argv)
    try:
        report = build_report(args.root.resolve(), args.state)
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(report, encoding="utf-8", newline="\n")
        else:
            print(report, end="")
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print("Attempt report failed: {}".format(exc))
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
