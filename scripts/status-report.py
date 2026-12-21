from __future__ import annotations

import argparse
import importlib.util
import json
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from evidence_constants import CATEGORY_KEYWORDS, relevant_categories, relevant_to_category

CATEGORIES = (
    "business filing",
    "tax",
    "labor/UI/workers comp",
    "industry regulator",
    "charity",
    "business portal",
    "local",
)
COUNT_KEYS = ("captured", "blocked", "no-content", "http-error", "error")
REASON_CODES = {
    "NOT_ATTEMPTED", "URL_NOT_FOUND", "BLOCKED_ANTIBOT", "TLS_ERROR",
    "REDIRECT_FAILURE", "NO_CONTENT_JS", "ROBOTS_DISALLOWED",
    "CATEGORY_NOT_LOCATED", "PENDING_LOCAL_CAPTURE", "NETWORK_UNAVAILABLE",
    "TOOL_DEFECT", "PROMOTED",
}


def load_validator(root: Path):
    path = root / "scripts" / "validate.py"
    spec = importlib.util.spec_from_file_location("status_report_validator", path)
    if spec is None or spec.loader is None:
        raise ValueError("could not load validate.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def load_attempt_report(root: Path):
    path = root / "scripts" / "attempt-report.py"
    spec = importlib.util.spec_from_file_location("status_report_attempt_report", path)
    if spec is None or spec.loader is None:
        raise ValueError("could not load attempt-report.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def counts_from_attempt_report(root: Path, sid: str):
    report = load_attempt_report(root).build_report(root, sid)
    match = re.search(r"(?m)^\| \*\*Total\*\* \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|$", report)
    if not match:
        raise ValueError("attempt-report.py did not produce a parseable total for {}".format(sid))
    total, captured, blocked, http_error, no_content, other = map(int, match.groups())
    if total != captured + blocked + http_error + no_content + other:
        raise ValueError("attempt-report.py total does not reconcile for {}".format(sid))
    return {"captured": captured, "blocked": blocked, "no-content": no_content, "http-error": http_error, "error": other}


def capture_records(root: Path, sid: str):
    raw = root / "evidence" / "raw" / sid
    records = []
    if raw.is_dir():
        for path in sorted(raw.glob("*.json")):
            try:
                item = json.loads(path.read_text(encoding="utf-8"))
                if isinstance(item, dict):
                    item["_path"] = path.relative_to(root).as_posix()
                    if not item.get("superseded_by"):
                        records.append(item)
            except (OSError, ValueError, json.JSONDecodeError):
                records.append({"capture_status": "error", "category": "unknown", "_path": path.relative_to(root).as_posix(), "error": "invalid capture JSON"})
    return records


def attempt_text(root: Path, sid: str) -> str:
    path = root / "docs" / "batch-notes" / "attempts" / (sid + ".md")
    return path.read_text(encoding="utf-8-sig") if path.is_file() else ""


def batch_members(root: Path):
    result = defaultdict(list)
    folder = root / "docs" / "batch-notes"
    for path in sorted(folder.glob("batch-*.md")):
        match = re.search(r"batch-(\d+)", path.name)
        if not match:
            continue
        batch = "batch-" + match.group(1)
        content = path.read_text(encoding="utf-8-sig")
        for row in re.finditer(r"(?m)^\|\s*([A-Z]{2})\s*\|\s*([^|]+)\|", content):
            sid = row.group(1).lower()
            second_column = row.group(2).strip().lower()
            is_header = sid == "id" and second_column == "successful captures"
            if not is_header and sid in {item["id"] for item in build_registry_ids(root)} and sid not in result[batch]:
                result[batch].append(sid)
    return result


def build_registry_ids(root: Path):
    validator = load_validator(root)
    registry = validator.parse_yaml_subset((root / "references" / "jurisdictions.yaml").read_text(encoding="utf-8-sig"))
    return [{"id": str(item.get("id", "")).lower()} for item in registry.get("jurisdictions", []) if isinstance(item, dict)]


def derive_reason_codes(root: Path, sid: str, status: str, records, log_text: str):
    codes = set()
    if status in {"routing", "research", "complete"}:
        codes.add("PROMOTED")
    elif not records and not log_text.strip():
        codes.add("NOT_ATTEMPTED")
    else:
        statuses = {str(item.get("capture_status", "error")) for item in records}
        if "blocked" in statuses:
            codes.add("PENDING_LOCAL_CAPTURE")
        if "no-content" in statuses:
            codes.add("NO_CONTENT_JS")
        for item in records:
            signals = " ".join(str(x) for x in item.get("block_signals", []))
            robots = str(item.get("robots_status", "")).lower()
            error = str(item.get("error", "")).lower()
            http_status = item.get("http_status")
            if http_status in (403, 429) or re.search(r"cf-chl|_incapsula_resource|request unsuccessful.*incapsula|px-captcha|pardon our interruption|access denied with reference", signals, re.I):
                codes.add("BLOCKED_ANTIBOT")
            if "robots.txt disallows" in robots or "robots.txt disallows" in error:
                codes.add("ROBOTS_DISALLOWED")
            if "tls" in error or "ssl" in error or item.get("tls_retry", "not-needed") != "not-needed" and item.get("capture_status") == "error":
                codes.add("TLS_ERROR")
            if "redirect" in error:
                codes.add("REDIRECT_FAILURE")
            if http_status == 404 or "404" in error:
                codes.add("URL_NOT_FOUND")
            if item.get("capture_status") == "error" and not any(word in error for word in ("tls", "ssl", "redirect")):
                codes.add("NETWORK_UNAVAILABLE")
            if "robots.txt could not be checked" in robots or "robots.txt could not be checked" in error:
                codes.add("NETWORK_UNAVAILABLE")

        category_urls = defaultdict(list)
        for item in records:
            if item.get("category") in CATEGORIES and item.get("requested_url"):
                category_urls[item["category"]].append(item)
        if any(
            len({item.get("requested_url") for item in items}) >= 2
            and len({item.get("requested_url") for item in items if item.get("capture_status") == "http-error" and item.get("http_status") == 404}) >= 2
            and not any(item.get("capture_status") == "captured" for item in items)
            for items in category_urls.values()
        ):
            codes.add("CATEGORY_NOT_LOCATED")
        if "TOOL_DEFECT" in log_text and re.search(r"(?:commit|fix)\s+[0-9a-f]{7,40}", log_text, re.I):
            codes.add("TOOL_DEFECT")
    return [code for code in sorted(codes) if code in REASON_CODES]


def yaml_quote(value):
    return json.dumps(str(value), ensure_ascii=False)


def yaml_lines(rows):
    lines = ["jurisdictions:"]
    for row in rows:
        lines.append("  - id: " + yaml_quote(row["id"]))
        lines.append("    pack_status: " + yaml_quote(row["pack_status"]))
        lines.append("    attempted: " + yaml_quote(row["attempt_band"]))
        lines.append("    last_capture_date: " + (yaml_quote(row["last_capture_date"]) if row["last_capture_date"] else "\"\""))
        lines.append("    capture_counts:")
        for key in COUNT_KEYS:
            lines.append("      " + key + ": " + str(row["capture_counts"][key]))
        lines.append("    categories_covered:")
        lines.extend("      - " + yaml_quote(value) for value in row["categories_covered"])
        if not row["categories_covered"]:
            lines[-1] = "    categories_covered: []"
        lines.append("    categories_missing:")
        lines.extend("      - " + yaml_quote(value) for value in row["categories_missing"])
        if not row["categories_missing"]:
            lines[-1] = "    categories_missing: []"
        lines.append("    reason_codes:")
        lines.extend("      - " + yaml_quote(value) for value in row["reason_codes"])
        if not row["reason_codes"]:
            lines[-1] = "    reason_codes: []"
        lines.append("    next_action: " + yaml_quote(row["next_action"]))
    return "\n".join(lines) + "\n"


def build_data(root: Path, existing_reasons=None):
    validator = load_validator(root)
    registry = validator.parse_yaml_subset((root / "references" / "jurisdictions.yaml").read_text(encoding="utf-8-sig"))
    prior = {item.get("id"): item for item in (existing_reasons or {}).get("jurisdictions", []) if isinstance(item, dict)}
    rows = []
    for entry in registry.get("jurisdictions", []):
        sid = str(entry.get("id", "")).lower()
        if sid == "ny" or entry.get("pack_status") in {"research", "complete"}:
            continue
        status = str(entry.get("pack_status", "scaffold"))
        records = capture_records(root, sid)
        capture_counts = counts_from_attempt_report(root, sid)
        dates = []
        for record in records:
            raw_date = str(record.get("captured_at_utc", ""))
            try:
                date_value = datetime.fromisoformat(raw_date.replace("Z", "+00:00"))
                if date_value.tzinfo is not None:
                    dates.append(date_value.astimezone(timezone.utc).date().isoformat())
            except ValueError:
                continue
        related = relevant_categories(records)
        covered = [category for category in CATEGORIES if related.get(category)]
        log_text = attempt_text(root, sid)
        missing = [category for category in CATEGORIES if category not in covered]
        old_action = str(prior.get(sid, {}).get("next_action", "")).strip()
        if old_action:
            next_action = old_action
        elif any(record.get("capture_status") == "blocked" for record in records):
            queues = sorted((root / "docs" / "batch-notes").glob("needs-local-capture-batch-*.md"))
            queue = next((path for path in queues if re.search(r"(?m)^" + re.escape(sid) + r"\t", path.read_text(encoding="utf-8-sig"))), None)
            queue_name = queue.relative_to(root).as_posix() if queue else "this jurisdiction's attempts log"
            next_action = "Complete local capture from " + queue_name + ", then ingest captures and review missing categories."
        elif missing:
            next_action = "Discover and capture official pages for: " + ", ".join(missing) + "; record two distinct candidate URLs per category."
        elif sum(capture_counts.values()) < 16:
            next_action = "Add at least {} capture attempts to reach the R11 minimum, confirm two distinct candidates in each required category, then review provenance.".format(16 - sum(capture_counts.values()))
        else:
            next_action = "Complete provenance review and evaluate routing readiness."
        rows.append({
            "id": sid,
            "pack_status": status,
            "attempted": bool(records or log_text.strip()),
            "attempt_band": ("0" if not records else "1–5" if len(records) <= 5 else "6–15" if len(records) <= 15 else "≥16"),
            "last_capture_date": max(dates) if dates else "",
            "capture_counts": capture_counts,
            "categories_covered": covered,
            "categories_missing": missing,
            "reason_codes": derive_reason_codes(root, sid, status, records, log_text),
            "next_action": next_action,
            "records": records,
        })
    return rows


def build_markdown(root: Path, rows, batches):
    status_counts = Counter(row["pack_status"] for row in rows)
    reason_counts = Counter(code for row in rows for code in row["reason_codes"])
    lines = ["# Jurisdiction routing upgrade status", "", "Generated from capture JSON, the jurisdiction registry, and attempts logs by `scripts/status-report.py`.", "", "## Overview", "", "| Pack status | Jurisdictions |", "|---|---:|"]
    for status in ("routing", "scaffold"):
        lines.append("| {} | {} |".format(status, status_counts[status]))
    lines.extend(["", "| Reason code | Jurisdictions |", "|---|---:|"])
    for code in sorted(REASON_CODES):
        if reason_counts[code]:
            lines.append("| {} | {} |".format(code, reason_counts[code]))
    lines.extend(["", "| Batch | Captures | captured | blocked | no-content | http-error | error |", "|---|---:|---:|---:|---:|---:|---:|"])
    for batch, members in sorted(batches.items()):
        batch_counts = Counter()
        total = 0
        for sid in members:
            row = next((item for item in rows if item["id"] == sid), None)
            if row:
                total += sum(row["capture_counts"].values())
                batch_counts.update(row["capture_counts"])
        lines.append("| {} | {} | {} | {} | {} | {} | {} |".format(batch, total, *(batch_counts[key] for key in COUNT_KEYS)))
    lines.extend(["", "## Jurisdiction details", "", "| Jurisdiction | Status | Attempted capture band | Raw active captures | captured / blocked / no-content | Relevant categories | Reason codes | Next action |", "|---|---|---|---:|---|---:|---|---|"])
    for row in sorted(rows, key=lambda item: item["id"]):
        counts = row["capture_counts"]
        reasons = ", ".join(row["reason_codes"]) or "—"
        action = row["next_action"].replace("|", "\\|")
        lines.append("| {} | {} | {} | {} | {} / {} / {} | {}/7 | {} | {} |".format(
            row["id"].upper(), row["pack_status"], row["attempt_band"],
            sum(counts.values()), counts["captured"], counts["blocked"], counts["no-content"],
            len(row["categories_covered"]), reasons, action,
        ))
    lines.extend(["", "## Root cause analysis", "", "<!-- conclusion -->", "<!-- Add evidence-based conclusions after generation. -->", "<!-- /conclusion -->", "", "## Priority order", "", "<!-- priority -->", "<!-- Add the next actions with the fewest remaining requirements first. -->", "<!-- /priority -->", ""])
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Generate jurisdiction capture status data and report.")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args(argv)
    root = args.root.resolve()
    reasons_path = root / "docs" / "status" / "reasons.yaml"
    report_path = root / "docs" / "status" / "status-report.md"
    try:
        validator = load_validator(root)
        existing = validator.parse_yaml_subset(reasons_path.read_text(encoding="utf-8-sig")) if reasons_path.is_file() else {}
        old_report = report_path.read_text(encoding="utf-8-sig") if report_path.is_file() else ""
        rows = build_data(root, existing)
        batches = batch_members(root)
        reasons_path.parent.mkdir(parents=True, exist_ok=True)
        reasons_path.write_text(yaml_lines(rows), encoding="utf-8", newline="\n")
        generated = build_markdown(root, rows, batches)
        for section, start, end in (("conclusion", "<!-- conclusion -->", "<!-- /conclusion -->"), ("priority", "<!-- priority -->", "<!-- /priority -->")):
            old_match = re.search(re.escape(start) + r"(.*?)" + re.escape(end), old_report, re.S)
            if old_match:
                new_match = re.search(re.escape(start) + r"(.*?)" + re.escape(end), generated, re.S)
                if new_match:
                    generated = generated[:new_match.start(1)] + old_match.group(1) + generated[new_match.end(1):]
        report_path.write_text(generated, encoding="utf-8", newline="\n")
        print("Generated {} jurisdiction rows and {} batch summaries.".format(len(rows), len(batches)))
        return 0
    except Exception as exc:
        print("Status report failed: {}: {}".format(type(exc).__name__, exc))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
