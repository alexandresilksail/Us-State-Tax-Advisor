from __future__ import annotations
import argparse
import gzip
import hashlib
from datetime import date
from datetime import datetime, timezone
import importlib.util
import json
import re
import subprocess
import unicodedata
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import urlparse

sys.path.insert(0, str(Path(__file__).resolve().parent))
from evidence_constants import CATEGORY_KEYWORDS, relevant_categories, relevant_to_category

STATUSES = {"scaffold", "routing", "research", "complete"}
COVERAGE = {"专题级", "导航级", "未覆盖"}
REQUIRED_PACK = {"profile.md", "overview.md", "sources.md", "inventory-log.md", "commercial-services-inventory.md", "verification-notes.md"}
PROFILE_FIELDS = {"jurisdiction", "jurisdiction_type", "pack_status", "evidence_schema_version", "local_layers", "state_specific_laws", "file_variants", "special_regimes"}
LOCAL_LAYERS = {"city-income-tax", "county-income-tax", "local-sales-tax", "local-business-tax", "home-rule-admin", "none"}
SOURCE_HEADER = ("Domain", "Authority type", "Entry URL", "Why official")
INVENTORY_HEADER_V1 = ("Category", "Page title", "URL", "Access date", "Services observed", "Evidence status")
INVENTORY_HEADER_V2 = ("Category", "Page title", "URL", "Access date", "Services observed", "Evidence status", "Capture ID")
COMMERCIAL_HEADER = ("Category", "Provider", "Parent", "Page title", "URL", "Access date", "Service evidence", "Status")
SUMMARY_HEADER = ("Category", "Verified independent providers", "Classification")
CATALOG_HEADER = ("Category", "Topic/service", "Lead authority", "Reference files", "Coverage")
INVENTORY_CATEGORIES = {"business filing", "tax", "labor/UI/workers comp", "industry regulator", "charity", "business portal", "local"}
STATUS_REASON_CODES = {"NOT_ATTEMPTED", "URL_NOT_FOUND", "BLOCKED_ANTIBOT", "TLS_ERROR", "REDIRECT_FAILURE", "NO_CONTENT_JS", "ROBOTS_DISALLOWED", "CATEGORY_NOT_LOCATED", "PENDING_LOCAL_CAPTURE", "NETWORK_UNAVAILABLE", "TOOL_DEFECT", "PROMOTED"}
SHARED_FILES = ("intake-checklists.md", "answer-template.md", "verification-protocol.md", "source-policy.md", "topic-map.md", "style-guide.md")
FORBIDDEN_SHARED = re.compile(r"\b(?:NYC|NY|MTA|PFL|DBL|MCTMT|Yonkers|New\s+York(?:\s+City)?)\b|纽约", re.I)
CHANGING_VALUE = re.compile(r"(?:\$\s?\d|\bUSD\s?\d|\b\d{1,2}/\d{1,2}/(?:19|20|21)\d{2}\b|\b\d+(?:\.\d+)?\s?(?:%|percent|per cent)|\b(?:19|20|21)\d{2}(?:[-/]\d{1,2}(?:[-/]\d{1,2})?)?\b|\b(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|Jun(?:e)?|Jul(?:y)?|Aug(?:ust)?|Sep(?:tember)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)\s+\d{1,2},?\s+(?:19|20|21)\d{2}\b)", re.I)
CORE_REFERENCES = {"overview.md", "profile.md", "sources.md", "inventory-log.md", "commercial-services-inventory.md"}
RESERVED = ("example.com", "example.org", "example.net", "example.invalid", "localhost")
SKILL_TOP_LEVEL = {"name", "description", "license", "compatibility", "metadata"}
SEMVER = re.compile(r"(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)(?:-[0-9A-Za-z.-]+)?(?:\+[0-9A-Za-z.-]+)?$")


def strip_comment(value):
    quote = None
    for index, char in enumerate(value):
        if quote:
            if char == quote: quote = None
        elif char in "'\"": quote = char
        elif char == "#" and (index == 0 or value[index - 1].isspace()): return value[:index].rstrip()
    return value.rstrip()


def split_list(value):
    out, start, quote = [], 0, None
    for index, char in enumerate(value):
        if quote:
            if char == quote: quote = None
        elif char in "'\"": quote = char
        elif char == ",": out.append(value[start:index].strip()); start = index + 1
    out.append(value[start:].strip())
    return out


def scalar(value):
    value = strip_comment(value.strip())
    if value in ("[]", "{}"): return [] if value == "[]" else {}
    if value.lower() in ("null", "~"): return None
    if value.lower() == "true": return True
    if value.lower() == "false": return False
    if re.fullmatch(r"-?\d+", value): return int(value)
    if value.startswith("[") and value.endswith("]"): return [scalar(item) for item in split_list(value[1:-1]) if item]
    if len(value) > 1 and value[0] == value[-1] and value[0] in "'\"": return value[1:-1]
    return value


def key_value(value):
    quote = None
    for index, char in enumerate(value):
        if quote:
            if char == quote: quote = None
        elif char in "'\"": quote = char
        elif char == ":" and (index + 1 == len(value) or value[index + 1].isspace()):
            return value[:index].strip(), value[index + 1:].strip()
    return None, None


def parse_yaml_subset(text):
    """Parse the registry/profile YAML subset, including comments and nested sequences."""
    lines = []
    for number, raw in enumerate(text.splitlines(), 1):
        raw = strip_comment(raw)
        if not raw.strip() or raw.strip() in ("---", "..."): continue
        indent = len(raw) - len(raw.lstrip(" "))
        if "\t" in raw[:indent + 1]: raise ValueError("invalid YAML tab indentation at line {}".format(number))
        lines.append((indent, raw.strip(), number))
    def parse(index, indent):
        is_list = lines[index][1] == "-" or lines[index][1].startswith("- ")
        result = [] if is_list else {}
        while index < len(lines) and lines[index][0] == indent:
            content, number = lines[index][1], lines[index][2]
            if is_list:
                if not (content == "-" or content.startswith("- ")): break
                item = content[1:].strip(); index += 1
                key, value = key_value(item)
                if key is None:
                    result.append(scalar(item)); continue
                record = {key: scalar(value) if value else {}}
                while index < len(lines) and lines[index][0] > indent:
                    child_indent, child, child_number = lines[index]
                    child_key, child_value = key_value(child)
                    if child_key is None:
                        nested, index = parse(index, child_indent)
                        if record[key] == {}: record[key] = nested
                        else: raise ValueError("unexpected nested sequence at line {}".format(child_number))
                    else:
                        index += 1
                        if child_key in record: raise ValueError("duplicate key {} at line {}".format(child_key, child_number))
                        if child_value: record[child_key] = scalar(child_value)
                        elif index < len(lines) and lines[index][0] > child_indent: record[child_key], index = parse(index, lines[index][0])
                        else: record[child_key] = {}
                result.append(record)
            else:
                key, value = key_value(content)
                if key is None: raise ValueError("expected mapping at line {}".format(number))
                index += 1
                if key in result: raise ValueError("duplicate key {} at line {}".format(key, number))
                if value: result[key] = scalar(value)
                elif index < len(lines) and lines[index][0] > indent: result[key], index = parse(index, lines[index][0])
                else: result[key] = {}
        return result, index
    if not lines: return {}
    result, index = parse(0, lines[0][0])
    if index != len(lines): raise ValueError("invalid YAML structure at line {}".format(lines[index][2]))
    return result


def read_table(text, header):
    lines = text.splitlines()
    for start, line in enumerate(lines):
        if not line.strip().startswith("|"): continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if tuple(cells) != tuple(header): continue
        rows = []
        for row_line in lines[start + 1:]:
            if row_line.lstrip().startswith("<!--"):
                continue
            if not row_line.strip().startswith("|"):
                break
            row = [cell.strip() for cell in row_line.strip().strip("|").split("|")]
            if all(set(cell) <= {"-", ":"} for cell in row): continue
            rows.append(row)
        return rows
    raise ValueError("missing table: {}".format(" | ".join(header)))


def load_profile(path):
    text = path.read_text(encoding="utf-8-sig")
    match = re.match(r"\A---\s*\n(.*?)\n---(?:\s|$)", text, re.S)
    if not match: raise ValueError("missing YAML frontmatter")
    value = parse_yaml_subset(match.group(1))
    if not isinstance(value, dict): raise ValueError("profile YAML must be a mapping")
    return value


def norm(value): return re.sub(r"[^\w\u4e00-\u9fff]+", "", unicodedata.normalize("NFKC", value).casefold())
def domain(host):
    host = (host or "").lower().rstrip(".")
    return host[4:] if host.startswith("www.") else host

def is_reserved(host):
    host = domain(host)
    return any(host == item or host.endswith("." + item) for item in RESERVED) or host.endswith((".example", ".invalid", ".test"))
def official_domain(host):
    host = domain(host)
    return host.endswith((".gov", ".mil")) or bool(re.search(r"(?:^|\.)[a-z]{2}\.us$", host))
def in_whitelist(host, whitelist):
    host = domain(host)
    return any(host == item or host.endswith("." + item) for item in whitelist)
def good_date(value): return bool(re.fullmatch(r"\d{4}-\d{2}-\d{2}", value.strip()))


def capture_services(capture):
    items = [item.get("text", "") for item in capture.get("links", []) if isinstance(item, dict)]
    items += [item.get("text", "") for item in capture.get("headings", []) if isinstance(item, dict)]
    items += [capture.get("h1", ""), capture.get("page_title", "")]
    return {norm(item) for item in items if item}


def active_capture_files(root, sid):
    raw = root / "evidence" / "raw" / sid
    captures = []
    if raw.is_dir():
        for capture_path in raw.glob("*.json"):
            try:
                capture = json.loads(capture_path.read_text(encoding="utf-8"))
            except Exception:
                continue
            if not capture.get("superseded_by"):
                captures.append((capture_path, capture))
    return captures


def capture_parser_module(root):
    path = root / "scripts" / "capture-evidence.py"
    spec = importlib.util.spec_from_file_location("capture_evidence_for_validation", path)
    if spec is None or spec.loader is None:
        raise ValueError("capture parser unavailable")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def attempt_report_module(root):
    path = root / "scripts" / "attempt-report.py"
    spec = importlib.util.spec_from_file_location("attempt_report_for_validation", path)
    if spec is None or spec.loader is None:
        raise ValueError("attempt report unavailable")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def validate_capture_row(root, sid, row, number, errors, parser_module=None):
    _, title, url, access_date, services, evidence_status, capture_id = row
    if not capture_id or ".." in Path(capture_id).parts or "\\" in capture_id:
        errors.append("{} inventory row {} has invalid capture_id".format(sid, number)); return
    expected_prefix = "evidence/raw/{}/".format(sid)
    if not capture_id.startswith(expected_prefix):
        errors.append("{} inventory row {} capture_id must point into {}".format(sid, number, expected_prefix)); return
    capture_path = (root / Path(capture_id)).resolve()
    raw_root = (root / "evidence" / "raw" / sid).resolve()
    try: capture_path.relative_to(raw_root)
    except ValueError:
        errors.append("{} inventory row {} capture_id escapes evidence directory".format(sid, number)); return
    if not capture_path.is_file():
        errors.append("{} inventory row {} capture file missing".format(sid, number)); return
    try:
        capture = json.loads(capture_path.read_text(encoding="utf-8"))
    except Exception as exc:
        errors.append("{} inventory row {} capture JSON invalid: {}".format(sid, number, exc)); return
    if evidence_status.lower() == "verified" and capture.get("capture_status") != "captured":
        if capture.get("capture_status") == "blocked":
            errors.append("{} inventory row {} blocked capture cannot be verified".format(sid, number))
        elif capture.get("capture_status") == "no-content":
            errors.append("{} inventory row {} no-content capture cannot be verified".format(sid, number))
        else:
            errors.append("{} inventory row {} verified evidence requires captured status".format(sid, number))
    if capture.get("jurisdiction") != sid or capture.get("category") != row[0]:
        errors.append("{} inventory row {} capture jurisdiction/category mismatch".format(sid, number))
    if evidence_status.lower() == "verified" and not (capture.get("links") or capture.get("headings") or capture.get("page_title") or capture.get("h1")):
        errors.append("{} inventory row {} verified capture has no extracted links or titles".format(sid, number))
    if not re.fullmatch(r"[0-9a-f]{64}", str(capture.get("response_sha256", "")), re.I):
        errors.append("{} inventory row {} capture response SHA-256 missing or invalid".format(sid, number))
    urls = {capture.get("final_url", "")}
    for hop in capture.get("redirect_chain", []):
        if isinstance(hop, dict): urls.update((hop.get("from", ""), hop.get("to", "")))
    if url not in urls:
        errors.append("{} inventory row {} URL does not match capture final URL or redirect chain".format(sid, number))
    if norm(title) != norm(str(capture.get("page_title", ""))):
        errors.append("{} inventory row {} page title does not match capture".format(sid, number))
    try:
        captured = datetime.fromisoformat(str(capture.get("captured_at_utc", "")).replace("Z", "+00:00"))
        if captured.tzinfo is None: raise ValueError("missing timezone")
        captured_date = captured.astimezone(timezone.utc).date().isoformat()
        if access_date != captured_date: errors.append("{} inventory row {} access date differs from capture UTC date".format(sid, number))
    except Exception:
        errors.append("{} inventory row {} capture UTC timestamp invalid".format(sid, number))
    captured_terms = capture_services(capture)
    selected = [item.strip() for item in services.split(";") if item.strip() and item.strip().lower() != "single-service"]
    for service in selected:
        if len(service) < 3:
            errors.append("{} inventory row {} service item must be at least three characters: {}".format(sid, number, service))
        elif norm(service) not in captured_terms:
            errors.append("{} inventory row {} service item not present in capture: {}".format(sid, number, service))
    if evidence_status.lower() == "verified":
        snapshot_id = capture.get("response_snapshot", "")
        if not snapshot_id:
            errors.append("{} inventory row {} verified capture snapshot missing".format(sid, number)); return
        snapshot_path = (root / Path(snapshot_id)).resolve()
        try:
            snapshot_path.relative_to(raw_root)
        except ValueError:
            errors.append("{} inventory row {} snapshot escapes evidence directory".format(sid, number)); return
        if not snapshot_path.is_file():
            errors.append("{} inventory row {} snapshot file missing".format(sid, number)); return
        try:
            response_body = gzip.decompress(snapshot_path.read_bytes())
        except Exception as exc:
            errors.append("{} inventory row {} snapshot gzip invalid: {}".format(sid, number, exc)); return
        digest = hashlib.sha256(response_body).hexdigest()
        if digest != capture.get("response_sha256"):
            errors.append("{} inventory row {} snapshot SHA-256 mismatch".format(sid, number))
        try:
            parser_module = parser_module or capture_parser_module(root)
            reparsed = parser_module.parse_page(response_body, {"Content-Type": "text/html; charset={}".format(capture.get("decoded_charset") or "utf-8")})
            for key in ("page_title", "h1", "links", "headings", "decoded_charset"):
                if reparsed.get(key) != capture.get(key):
                    errors.append("{} inventory row {} snapshot reparse {} mismatch".format(sid, number, key))
        except Exception as exc:
            errors.append("{} inventory row {} snapshot reparse failed: {}".format(sid, number, exc))


def validate_sources(pack, status, errors):
    try: rows = read_table((pack / "sources.md").read_text(encoding="utf-8-sig"), SOURCE_HEADER)
    except Exception as exc: errors.append("{} sources table invalid: {}".format(pack.name, exc)); return set()
    if status != "scaffold" and not rows: errors.append("{} non-scaffold requires source whitelist".format(pack.name))
    whitelist, exception_count = set(), 0
    for n, row in enumerate(rows, 1):
        if len(row) != 4: errors.append("{} source row must have four fields".format(pack.name)); continue
        hosts = [domain(x.strip().strip("`")) for x in re.split(r"[,;\s]+", row[0]) if x.strip()]
        if row[1] not in {"state-agency", "local-agency", "filing-system", "legal-text", "federal"}: errors.append("{} invalid Authority type".format(pack.name))
        url = urlparse(row[2])
        if url.scheme != "https" or not url.hostname or not any(domain(url.hostname) == h or domain(url.hostname).endswith("." + h) for h in hosts): errors.append("{} source Entry URL must be HTTPS and match Domain".format(pack.name))
        exception = bool(re.search(r"\bexception\b", row[3], re.I))
        exception_count += int(exception)
        if exception and len(row[3].split()) < 3: errors.append("{} exception requires an explanation".format(pack.name))
        if not row[3].strip(): errors.append("{} source Why official is required".format(pack.name))
        for host in hosts:
            if is_reserved(host): errors.append("{} source uses reserved example domain".format(pack.name))
            if not official_domain(host) and not exception: errors.append("{} nonofficial source requires exception rationale".format(pack.name))
            whitelist.add(host)
    if rows and exception_count * 2 > len(rows): errors.append("{} exception sources exceed half of rows".format(pack.name))
    return whitelist


def validate_profile(profile, sid, pack, errors):
    missing = PROFILE_FIELDS - set(profile)
    if missing: errors.append("{} profile missing fields: {}".format(sid, ", ".join(sorted(missing))))
    if str(profile.get("jurisdiction", "")).lower() != sid: errors.append("{} jurisdiction mismatch".format(sid))
    if profile.get("jurisdiction_type") not in ("state", "district"): errors.append("{} invalid jurisdiction_type".format(sid))
    status = profile.get("pack_status")
    schema = profile.get("evidence_schema_version")
    if schema not in (1, 2): errors.append("{} evidence_schema_version must be 1 or 2".format(sid))
    if schema == 1:
        if sid != "ny" or profile.get("evidence_provenance") != "legacy-manual": errors.append("{} schema 1 is reserved for NY legacy-manual evidence".format(sid))
        if status == "complete": errors.append("{} legacy-manual evidence cannot be complete; recapture before upgrade".format(sid))
    elif schema == 2 and profile.get("evidence_provenance") == "legacy-manual":
        errors.append("{} schema 2 cannot be marked legacy-manual".format(sid))
    if status not in STATUSES: errors.append("{} invalid pack_status".format(sid))
    if not isinstance(profile.get("local_layers"), list): errors.append("{} local_layers must be list".format(sid))
    elif any(layer not in LOCAL_LAYERS for layer in profile.get("local_layers", [])): errors.append("{} invalid local_layers value".format(sid))
    for key in ("state_specific_laws", "special_regimes"):
        if not isinstance(profile.get(key), list): errors.append("{} {} must be list".format(sid, key))
    if "leak_terms" in profile and not isinstance(profile.get("leak_terms"), list): errors.append("{} leak_terms must be list".format(sid))
    status = profile.get("pack_status")
    if status in {"routing", "research", "complete"}:
        evidence = profile.get("local_layers_evidence")
        if not isinstance(evidence, list):
            errors.append("{} non-scaffold requires local_layers_evidence".format(sid))
        else:
            layers = {item.get("layer") for item in evidence if isinstance(item, dict)}
            for layer in profile.get("local_layers", []):
                if layer not in layers: errors.append("{} local layer lacks evidence: {}".format(sid, layer))
            try:
                inventory = (pack / "inventory-log.md").read_text(encoding="utf-8-sig")
                logged_urls = {url.rstrip(".,;") for url in re.findall(r"https://[^\s)\]>]+", inventory)}
                for item in evidence:
                    if not isinstance(item, dict) or item.get("layer") not in LOCAL_LAYERS or not item.get("evidence_url"):
                        errors.append("{} invalid local_layers_evidence item".format(sid)); continue
                    if item.get("evidence_url").rstrip(".,;") not in logged_urls:
                        errors.append("{} local layer evidence URL not in inventory".format(sid))
            except OSError as exc: errors.append("{} local layer evidence inventory unreadable: {}".format(sid, exc))
    variants = profile.get("file_variants")
    if not isinstance(variants, dict): errors.append("{} file_variants must be mapping".format(sid))
    else:
        for key, name in variants.items():
            if name:
                target=(pack / str(name)).resolve()
                try: target.relative_to(pack.resolve())
                except ValueError: errors.append("{} file_variants escapes pack {}".format(sid,name)); continue
                if not target.is_file(): errors.append("{} file_variants missing {}".format(sid, name))
    if status == "complete":
        att = profile.get("completion_attestation")
        if not isinstance(att, dict) or any(not str(att.get(key, "")).strip() for key in ("reviewer", "review_date", "evidence_commit")): errors.append("{} complete requires completion_attestation reviewer/review_date/evidence_commit".format(sid))
        elif not good_date(str(att.get("review_date", ""))): errors.append("{} completion_attestation review_date must be YYYY-MM-DD".format(sid))


def validate_status_reasons(root, entries, errors):
    path = root / "docs" / "status" / "reasons.yaml"
    try:
        data = parse_yaml_subset(path.read_text(encoding="utf-8-sig"))
        rows = data.get("jurisdictions") if isinstance(data, dict) else None
        if not isinstance(rows, list):
            errors.append("status reasons jurisdictions must be a list")
            return
    except Exception as exc:
        errors.append("status reasons file missing or invalid: {}".format(exc))
        return
    by_id = {}
    for row in rows:
        if not isinstance(row, dict) or not row.get("id"):
            errors.append("status reasons contains an invalid jurisdiction row")
            continue
        sid = str(row["id"]).lower()
        if sid in by_id:
            errors.append("status reasons duplicate jurisdiction {}".format(sid))
        by_id[sid] = row
    registry = {str(item.get("id", "")).lower(): item for item in entries if isinstance(item, dict)}
    expected = {sid for sid, item in registry.items() if sid != "ny" and item.get("pack_status") not in {"research", "complete"}}
    for sid in sorted(expected - set(by_id)):
        errors.append("status reasons missing jurisdiction {}".format(sid))
    allowed = {sid for sid in registry if sid != "ny"}
    for sid in sorted(set(by_id) - allowed):
        errors.append("status reasons has unexpected jurisdiction {}".format(sid))
    for sid in sorted(expected & set(by_id)):
        row = by_id[sid]
        entry = registry[sid]
        reasons = row.get("reason_codes", [])
        if not isinstance(reasons, list):
            errors.append("{} reason_codes must be a list".format(sid)); continue
        unknown = set(reasons) - STATUS_REASON_CODES
        if unknown:
            errors.append("{} has invalid reason code(s): {}".format(sid, ", ".join(sorted(str(x) for x in unknown))))
        captures = [capture for _path, capture in active_capture_files(root, sid)]
        status_counts = Counter(str(item.get("capture_status", "error")) for item in captures)
        expected_count_keys = {"captured", "blocked", "no-content", "http-error", "error"}
        row_counts = row.get("capture_counts")
        if not isinstance(row_counts, dict) or set(row_counts) != expected_count_keys:
            errors.append("{} status capture_counts must contain captured/blocked/no-content/http-error/error".format(sid))
        else:
            normalized_counts = {
                "captured": status_counts["captured"],
                "blocked": status_counts["blocked"],
                "no-content": status_counts["no-content"],
                "http-error": status_counts["http-error"],
                "error": sum(count for key, count in status_counts.items() if key not in expected_count_keys - {"error"}),
            }
            if any(row_counts.get(key) != value for key, value in normalized_counts.items()):
                errors.append("{} status capture_counts contradict attempt-report.py capture data".format(sid))
        attempts_path = root / "docs" / "batch-notes" / "attempts" / (sid + ".md")
        count = len(captures)
        expected_band = "0" if count == 0 else "1–5" if count <= 5 else "6–15" if count <= 15 else "≥16"
        if row.get("attempted") != expected_band:
            errors.append("{} attempted capture band contradicts captures and attempts record".format(sid))
        capture_dates = []
        for capture in captures:
            try:
                timestamp = datetime.fromisoformat(str(capture.get("captured_at_utc", "")).replace("Z", "+00:00"))
                if timestamp.tzinfo is not None:
                    capture_dates.append(timestamp.astimezone(timezone.utc).date().isoformat())
            except ValueError:
                continue
        if row.get("last_capture_date", "") != (max(capture_dates) if capture_dates else ""):
            errors.append("{} last_capture_date contradicts UTC capture timestamps".format(sid))
        related = relevant_categories(captures)
        expected_covered = {category for category, urls in related.items() if urls}
        covered = row.get("categories_covered")
        if not isinstance(covered, list) or set(covered) != expected_covered:
            errors.append("{} categories_covered contradicts captured evidence".format(sid))
        if row.get("categories_missing") != [category for category in ("business filing", "tax", "labor/UI/workers comp", "industry regulator", "charity", "business portal", "local") if category not in expected_covered]:
            errors.append("{} categories_missing contradicts captured evidence".format(sid))
        if "NOT_ATTEMPTED" in reasons and sum(status_counts.values()) > 0:
            errors.append("{} NOT_ATTEMPTED contradicts existing capture data".format(sid))
        if "NOT_ATTEMPTED" in reasons and (root / "docs" / "batch-notes" / "attempts" / (sid + ".md")).is_file():
            errors.append("{} NOT_ATTEMPTED contradicts attempts record".format(sid))
        if "PROMOTED" in reasons and entry.get("pack_status") not in {"routing", "research", "complete"}:
            errors.append("{} PROMOTED requires routing or higher pack status".format(sid))
        if "BLOCKED_ANTIBOT" in reasons and not any(item.get("http_status") in (403, 429) or re.search(r"cf-chl|_incapsula_resource|request unsuccessful.*incapsula|px-captcha|pardon our interruption|access denied with reference", " ".join(str(x) for x in item.get("block_signals", [])), re.I) for item in captures):
            errors.append("{} BLOCKED_ANTIBOT contradicts capture data".format(sid))
        if "PENDING_LOCAL_CAPTURE" in reasons and status_counts["blocked"] == 0:
            errors.append("{} PENDING_LOCAL_CAPTURE contradicts zero blocked captures".format(sid))
        if "NO_CONTENT_JS" in reasons and status_counts["no-content"] == 0:
            errors.append("{} NO_CONTENT_JS contradicts zero no-content captures".format(sid))
        if "TLS_ERROR" in reasons and not any("tls" in str(item.get("error", "")).lower() or "ssl" in str(item.get("error", "")).lower() for item in captures):
            errors.append("{} TLS_ERROR contradicts capture data".format(sid))
        if "REDIRECT_FAILURE" in reasons and not any("redirect" in str(item.get("error", "")).lower() for item in captures):
            errors.append("{} REDIRECT_FAILURE contradicts capture data".format(sid))
        if "URL_NOT_FOUND" in reasons and not any(item.get("http_status") == 404 or "404" in str(item.get("error", "")) for item in captures):
            errors.append("{} URL_NOT_FOUND contradicts capture data".format(sid))
        if "NETWORK_UNAVAILABLE" in reasons and not any(item.get("capture_status") == "error" or "could not be checked" in str(item.get("robots_status", "")).lower() for item in captures):
            errors.append("{} NETWORK_UNAVAILABLE contradicts capture data".format(sid))
        if "CATEGORY_NOT_LOCATED" in reasons:
            by_category = {}
            for item in captures:
                category = item.get("category")
                if category in INVENTORY_CATEGORIES:
                    if item.get("capture_status") == "http-error" and item.get("http_status") == 404 and item.get("requested_url"):
                        by_category.setdefault(category, set()).add(item.get("requested_url"))
            eligible = any(len(urls) >= 2 and not any(item.get("category") == category and item.get("capture_status") == "captured" for item in captures) for category, urls in by_category.items())
            if not eligible:
                errors.append("{} CATEGORY_NOT_LOCATED requires two distinct unsuccessful candidate URLs for a category".format(sid))
        if "TOOL_DEFECT" in reasons:
            attempt_path = root / "docs" / "batch-notes" / "attempts" / (sid + ".md")
            log_text = attempt_path.read_text(encoding="utf-8-sig") if attempt_path.is_file() else ""
            if not re.search(r"(?:commit|fix)\s+[0-9a-f]{7,40}", log_text, re.I):
                errors.append("{} TOOL_DEFECT requires a cited fixing commit in attempts record".format(sid))


def validate_hardcoded(pack, errors):
    for path in pack.rglob("*.md"):
        try: lines = path.read_text(encoding="utf-8-sig").splitlines()
        except Exception as exc: errors.append("{} invalid UTF-8: {}".format(path.relative_to(pack), exc)); continue
        observed = False
        table_header = None
        attestation_indent = None
        for n, line in enumerate(lines, 1):
            opener = re.search(r"<!--\s*observed(?::(.*?))?\s*-->", line, re.I)
            if opener:
                detail = opener.group(1) or ""
                if not re.search(r"source\s*=\s*https://\S+", detail, re.I) or not re.search(r"access_date\s*=\s*\d{4}-\d{2}-\d{2}", detail, re.I): errors.append("{}:{} observed block header needs source URL and access_date".format(path.relative_to(pack), n))
                date_match=re.search(r"access_date\s*=\s*(\d{4}-\d{2}-\d{2})",detail,re.I)
                if date_match:
                    try: date.fromisoformat(date_match.group(1))
                    except ValueError: errors.append("{}:{} observed access_date is invalid".format(path.relative_to(pack),n))
                observed = True; continue
            if re.search(r"<!--\s*/observed\s*-->", line, re.I): observed = False; continue
            if observed: continue
            if line.lstrip().startswith("|"):
                cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
                if path.name == "inventory-log.md" and tuple(cells) in {INVENTORY_HEADER_V1, INVENTORY_HEADER_V2}: table_header = tuple(cells); continue
                if path.name == "commercial-services-inventory.md" and tuple(cells) == COMMERCIAL_HEADER: table_header = COMMERCIAL_HEADER; continue
                if table_header and len(cells) == len(table_header) and not all(set(cell) <= {"-", ":"} for cell in cells):
                    date_index = table_header.index("Access date")
                    if date_index < len(cells) and good_date(cells[date_index]):
                        cells.pop(date_index)
                    line = " | ".join(cells)
            else:
                if line.startswith("## ") or not line.strip(): table_header = None
                if path.name == "profile.md":
                    indent=len(line)-len(line.lstrip())
                    if re.match(r"^\s*completion_attestation:\s*$",line): attestation_indent=indent
                    elif line.strip() and attestation_indent is not None and indent <= attestation_indent and not line.lstrip().startswith("#"): attestation_indent=None
                    if attestation_indent is not None and indent > attestation_indent and re.match(r"\s*review_date:\s*\d{4}-\d{2}-\d{2}\s*$",line):
                        try: date.fromisoformat(line.split(":",1)[1].strip())
                        except ValueError: errors.append("{}:{} completion_attestation review_date is invalid".format(path.relative_to(pack),n))
                        else: continue
            if CHANGING_VALUE.search(line): errors.append("{}:{} hard-coded amount/rate/date".format(path.relative_to(pack), n))
        if observed: errors.append("{} observed block is unclosed".format(path.relative_to(pack)))


def validate(root, previous_ref=None):
    errors=[]; refs=root/"references"; states=refs/"states"; cats=refs/"catalogs"
    if not states.is_dir() or not cats.is_dir(): return ["missing state or catalog directory"]
    validate_skill_metadata(root, errors)
    state_ids={p.name.lower() for p in states.iterdir() if p.is_dir()}; catalog_ids={p.stem.lower() for p in cats.glob("*.md")}
    try:
        registry=parse_yaml_subset((refs/"jurisdictions.yaml").read_text(encoding="utf-8-sig")); entries=registry.get("jurisdictions")
        if not isinstance(entries,list): raise ValueError("jurisdictions must be list")
    except Exception as exc: return ["registry YAML parse error: {}".format(exc)]
    registry_map={str(e.get("id","")).lower():e for e in entries if isinstance(e,dict)}
    validate_status_reasons(root, entries, errors)
    ids=set(registry_map); names=[str(e.get("name","")) for e in entries if isinstance(e,dict)]
    if len(ids)!=51: errors.append("registry must have 51 unique entries")
    districts=[e for e in entries if isinstance(e,dict) and e.get("type")=="district"]
    if len(districts)!=1 or str(districts[0].get("id","")).lower()!="dc": errors.append("DC must be the unique district")
    for sid in sorted((state_ids|catalog_ids)-ids): errors.append("{} missing from registry".format(sid))
    for sid in sorted(catalog_ids-state_ids): errors.append("orphan catalog {}".format(sid))
    for sid in sorted(state_ids-catalog_ids): errors.append("orphan pack {}".format(sid))
    for sid, entry in sorted(registry_map.items()):
        if entry.get("pack_status") != "scaffold" and (sid not in state_ids or sid not in catalog_ids):
            errors.append("{} non-scaffold pack and catalog are both required".format(sid))
    profiles={}; catalogs={}
    for sid in sorted(state_ids & catalog_ids):
        pack=states/sid; missing=REQUIRED_PACK-{p.name for p in pack.iterdir() if p.is_file()}
        if missing: errors.append("{} missing required pack files: {}".format(sid,", ".join(sorted(missing)))); continue
        try: profile=load_profile(pack/"profile.md")
        except Exception as exc: errors.append("{} profile YAML error: {}".format(sid,exc)); continue
        profiles[sid]=profile; validate_profile(profile,sid,pack,errors); status=profile.get("pack_status")
        reg=registry_map.get(sid,{})
        if reg.get("pack_status")!=status: errors.append("{} registry/profile pack_status mismatch".format(sid))
        if reg.get("type")!=profile.get("jurisdiction_type"): errors.append("{} registry/profile type mismatch".format(sid))
        minimum=reg.get("min_inventory_rows",registry.get("min_inventory_rows",8))
        if isinstance(minimum,str) and minimum.isdigit(): minimum=int(minimum)
        if not isinstance(minimum,int) or minimum<1: errors.append("{} min_inventory_rows must be positive integer".format(sid)); minimum=8
        whitelist=validate_sources(pack,status,errors)
        inventory_header = INVENTORY_HEADER_V2 if profile.get("evidence_schema_version") == 2 else INVENTORY_HEADER_V1
        try: inv=read_table((pack/"inventory-log.md").read_text(encoding="utf-8-sig"),inventory_header)
        except Exception as exc: errors.append("{} inventory table invalid: {}".format(sid,exc)); inv=[]
        if status=="scaffold" and inv: errors.append("{} scaffold inventory must be empty".format(sid))
        if status in {"routing","research","complete"}:
            if len(inv)<minimum: errors.append("{} inventory below min_inventory_rows {}".format(sid,minimum))
            seen_cats=set()
            seen_category_urls={}
            seen_url_category={}
            for n,row in enumerate(inv,1):
                expected_fields = 7 if profile.get("evidence_schema_version") == 2 else 6
                if len(row)!=expected_fields: errors.append("{} inventory row {} needs {} evidence fields for schema {}".format(sid,n,expected_fields,profile.get("evidence_schema_version"))); continue
                if expected_fields == 7:
                    category,title,url,date,services,evidence,capture_id=row
                    validate_capture_row(root,sid,row,n,errors)
                    try:
                        capture = json.loads((root / Path(capture_id)).read_text(encoding="utf-8"))
                        if evidence.lower() == "verified" and not relevant_to_category(capture, category):
                            errors.append("{} inventory row {} is not relevant to category {}".format(sid, n, category))
                        effective_url = capture.get("final_url") or url
                        prior_category = seen_url_category.get(effective_url)
                        if prior_category and prior_category != category:
                            errors.append("{} inventory URL cannot count for multiple categories: {}".format(sid, url))
                        seen_url_category[effective_url] = category
                    except Exception:
                        pass
                else:
                    category,title,url,date,services,evidence=row
                seen_cats.add(category); host=urlparse(url).hostname
                if expected_fields == 7:
                    category_url = url.rstrip(".,;")
                    if category_url in seen_category_urls.setdefault(category, set()):
                        errors.append("{} inventory duplicate URL within category {}".format(sid, category))
                    seen_category_urls[category].add(category_url)
                if category not in INVENTORY_CATEGORIES: errors.append("{} inventory row {} invalid Category".format(sid,n))
                if not title.strip() or not good_date(date) or not services.strip() or evidence.lower()!="verified" or re.search(r"placeholder|official service \d+|todo|待核实", title, re.I): errors.append("{} inventory row {} evidence incomplete or placeholder".format(sid,n))
                if "single-service" not in services.lower() and len([item for item in services.split(";") if item.strip()]) < 2: errors.append("{} inventory row {} Services observed needs two semicolon-separated items or single-service".format(sid,n))
                if urlparse(url).scheme!="https" or not host or not in_whitelist(host,whitelist): errors.append("{} inventory URL host not whitelisted".format(sid))
            if seen_cats!=INVENTORY_CATEGORIES: errors.append("{} inventory missing required category coverage".format(sid))
        try:
            body=(pack/"commercial-services-inventory.md").read_text(encoding="utf-8-sig")
            evidence_rows=read_table(body,COMMERCIAL_HEADER); summary=read_table(body,SUMMARY_HEADER); verified={}; parents=set()
            for n,row in enumerate(evidence_rows,1):
                if len(row)!=8: errors.append("{} commercial evidence row malformed".format(sid)); continue
                category,provider,parent,title,url,date,service,state=row; host=urlparse(url).hostname
                if state.lower() not in {"verified","unverified","pending"}: errors.append("{} commercial evidence status invalid".format(sid))
                if urlparse(url).scheme!="https" or not host or is_reserved(host): errors.append("{} commercial provider URL must be real HTTPS".format(sid))
                if host and in_whitelist(host,whitelist): errors.append("{} commercial provider URL mixes with agency whitelist".format(sid))
                if status=="scaffold": errors.append("{} scaffold commercial evidence must be empty".format(sid))
                if state.lower()=="verified":
                    if not provider.strip() or not parent.strip() or not title.strip() or not good_date(date) or not service.strip(): errors.append("{} verified provider evidence incomplete".format(sid))
                    key=(category.casefold(),norm(parent))
                    if key in parents: errors.append("{} duplicate parent brand".format(sid))
                    parents.add(key); verified[category]=verified.get(category,0)+1
            if status=="complete" and not summary: errors.append("{} complete commercial census needs classified categories".format(sid))
            summary_categories={row[0] for row in summary if len(row)==3}
            for row in evidence_rows:
                if len(row)==8 and row[0] not in summary_categories: errors.append("{} commercial evidence category missing from summary".format(sid))
            for row in summary:
                if len(row)!=3: errors.append("{} commercial summary row malformed".format(sid)); continue
                category,count_text,classification=row
                try: count=int(count_text)
                except ValueError: errors.append("{} commercial count must be integer".format(sid)); continue
                if count!=verified.get(category,0): errors.append("{} commercial verified count mismatch".format(sid))
                if status in {"research","complete"} and not re.fullmatch(r"major|below-threshold-with-count:\s*\d+",classification,re.I): errors.append("{} commercial category needs explicit major or below-threshold-with-count".format(sid))
                if count<20 and re.search(r"\bmajor\b",classification,re.I): errors.append("{} category below 20 cannot be major".format(sid))
                if count>=20 and not re.match(r"major\b",classification,re.I): errors.append("{} category at 20 must be major".format(sid))
        except Exception as exc: errors.append("{} commercial inventory schema error: {}".format(sid,exc)); summary=[]
        try: rows=read_table((cats/(sid+".md")).read_text(encoding="utf-8-sig"),CATALOG_HEADER); catalogs[sid]=rows
        except Exception as exc: errors.append("{} catalog table invalid: {}".format(sid,exc)); rows=[]
        topic_names=set()
        for n,row in enumerate(rows,1):
            if len(row)!=5: errors.append("{} catalog row malformed".format(sid)); continue
            if norm(row[1]) in topic_names: errors.append("{} duplicate catalog topic".format(sid))
            topic_names.add(norm(row[1]))
            if row[4] not in COVERAGE: errors.append("{} invalid catalog coverage".format(sid))
            refs_in_row=re.findall(r"`([^`]+\.md)`",row[3])
            if status in {"research","complete"} and not refs_in_row: errors.append("{} research catalog requires topic references".format(sid))
            if row[3].strip() and not refs_in_row: errors.append("{} catalog reference syntax malformed".format(sid))
            for reference in refs_in_row:
                target=(refs/reference).resolve()
                try: target.relative_to(pack.resolve())
                except ValueError: errors.append("{} catalog reference escapes own pack".format(sid)); continue
                if not target.is_file(): errors.append("{} catalog reference missing {}".format(sid,reference)); continue
                if target.name in CORE_REFERENCES: errors.append("{} catalog reference cannot use core file {}".format(sid,target.name))
        if status in {"research","complete"}:
            if not rows: errors.append("{} research catalog requires topic rows".format(sid))
            if rows and len({r[4] for r in rows if len(r)==5})<2: errors.append("{} catalog all rows same coverage placeholder".format(sid))
            if rows and all("/ applicable agency" in r[2].lower() for r in rows if len(r)==5): errors.append("{} catalog all authorities generic placeholder".format(sid))
        if status=="complete" and any(len(r)==5 and r[4]=="未覆盖" for r in rows): errors.append("{} complete catalog has uncovered topics".format(sid))
        for topic in pack.rglob("*.md"):
            if topic.name in {"profile.md","sources.md","inventory-log.md","commercial-services-inventory.md"}: continue
            text=topic.read_text(encoding="utf-8-sig")
            if "Known pitfalls" not in text: errors.append("{} topic missing Known pitfalls: {}".format(sid,topic.relative_to(pack)))
            if "Recommended second-source type" not in text and "Recommended second-source types" not in text: errors.append("{} topic missing Recommended second-source type: {}".format(sid,topic.relative_to(pack)))
            urls=list(dict.fromkeys(re.findall(r"https://[^\s)\]>]+",text)))
            official=[u.rstrip(".,;") for u in urls if in_whitelist(urlparse(u.rstrip(".,;")).hostname,whitelist)]
            is_topic=any(len(row)==5 and topic.name in row[3] for row in rows)
            if status in {"routing","research","complete"} and is_topic and len(official)<3 and any(row[4]=="专题级" and topic.name in row[3] for row in rows if len(row)==5): errors.append("{}专题级 topic requires three distinct whitelisted links: {}".format(sid,topic.name))
            if status=="complete" and is_topic and (len(text)<600 or len(re.findall(r"(?m)^#{2,3} ",text))<4 or len(official)<3): errors.append("{} complete topic below content/chapter/link minimum: {}".format(sid,topic.name))
        eval_file=root/"evals"/"states"/(sid+".md")
        if status!="scaffold" and not eval_file.is_file(): errors.append("{} non-scaffold needs evals file".format(sid))
        if status=="scaffold" and eval_file.exists(): errors.append("{} scaffold must not have evals file".format(sid))
        validate_hardcoded(pack,errors)
    attempts_dir=root/"docs"/"batch-notes"/"attempts"
    if attempts_dir.is_dir():
        for attempt_file in sorted(attempts_dir.glob("*.md")):
            attempt_text = attempt_file.read_text(encoding="utf-8-sig")
            match=re.search(r"(?im)^#\s+([a-z]{2})\s+attempts\s*$",attempt_text)
            if not match: continue
            sid=match.group(1).lower()
            disposition_match = re.search(r"(?im)^Disposition:\s*(in-progress|exhausted)\s*$", attempt_text)
            if not disposition_match:
                errors.append("{} attempts requires Disposition: in-progress or exhausted".format(sid))
                continue
            disposition = disposition_match.group(1).lower()
            if not re.search(r"(?im)^Next action:\s*\S", attempt_text):
                errors.append("{} in-progress attempts require a next_action".format(sid))
            if disposition == "in-progress":
                continue
            totals={category:0 for category in INVENTORY_CATEGORIES}
            total=0
            captures=[]
            for capture_path, capture in active_capture_files(root, sid):
                total+=1
                if capture.get("category") in totals: totals[capture["category"]]+=1
                captures.append(capture)
            if total<16:
                errors.append("{} exhausted attempts requires at least 16 capture attempts; found {}".format(sid,total))
            for category,count in sorted(totals.items()):
                if count<2:
                    errors.append("{} exhausted attempts requires at least 2 captures for category {}; found {}".format(sid,category,count))
            report_marker = "## attempt-report.py output"
            if report_marker not in attempt_text:
                errors.append("{} exhausted attempts must include pasted attempt-report.py output".format(sid))
            else:
                try:
                    expected_report = attempt_report_module(root).build_report(root, sid).strip()
                    pasted_report = attempt_text.split(report_marker, 1)[1]
                    if expected_report not in pasted_report:
                        errors.append("{} pasted attempt-report.py output does not match evidence/raw".format(sid))
                except Exception as exc:
                    errors.append("{} attempt report could not be verified: {}".format(sid, exc))
            no_content = [capture for capture in captures if capture.get("capture_status") == "no-content"]
            if no_content:
                followup = re.search(r"(?ims)^##\s+No-content follow-up\b(.*?)(?=^##\s|\Z)", attempt_text)
                if not followup:
                    errors.append("{} no-content pages require a No-content follow-up section".format(sid))
                for capture in no_content:
                    source = urlparse(str(capture.get("requested_url", "")))
                    alternatives = [
                        other for other in captures
                        if other.get("category") == capture.get("category")
                        and other.get("requested_url") != capture.get("requested_url")
                        and urlparse(str(other.get("requested_url", ""))).hostname == source.hostname
                    ]
                    if not alternatives:
                        errors.append("{} no-content category {} requires another same-agency list or sitemap attempt".format(sid, capture.get("category", "unknown")))
    leak_terms={str(term) for profile in profiles.values() for term in profile.get("leak_terms",[]) if isinstance(term,str) and term}
    blocklist=leak_terms|{name for name in names if name}
    for filename in SHARED_FILES+("SKILL.md","README.md"):
        path=refs/filename if filename in SHARED_FILES else root/filename
        if not path.is_file(): continue
        text=path.read_text(encoding="utf-8-sig")
        if FORBIDDEN_SHARED.search(text): errors.append("{} contains reserved NY leak terms".format(path.relative_to(root)))
        for term in blocklist:
            if re.search(r"(?<!\w){}(?!\w)".format(re.escape(term)),text,re.I): errors.append("{} contains jurisdiction leak term {}".format(path.relative_to(root),term))
    if previous_ref:
        for sid,profile in profiles.items():
            if profile.get("pack_status")!="complete": continue
            rel="references/states/{}/profile.md".format(sid)
            try:
                old=subprocess.run(["git","show","{}:{}".format(previous_ref,rel)],cwd=root,capture_output=True,text=True,check=True).stdout
                old_profile=load_profile_text(old)
                if old_profile.get("pack_status")!="complete" and old_profile.get("completion_attestation")==profile.get("completion_attestation"): errors.append("{} complete transition must change completion_attestation".format(sid))
            except Exception as exc: errors.append("{} previous profile comparison failed: {}".format(sid,exc))
    if not any(error.startswith("orphan") or "missing required pack files" in error for error in errors):
        try:
            spec=importlib.util.spec_from_file_location("topic_index",root/"scripts"/"build-topic-index.py"); module=importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
            module.ROOT=root; module.REFERENCES=refs; module.CATALOGS=cats; module.OUTPUT=refs/"topic-catalog.md"
            for path in sorted(cats.glob("*.md")): errors.extend(module.inspect_catalog(path)[2])
        except Exception as exc: errors.append("topic index validation error: {}".format(exc))
    return errors


def load_profile_text(text):
    match=re.match(r"\A---\s*\n(.*?)\n---(?:\s|$)",text,re.S)
    if not match: raise ValueError("missing profile frontmatter")
    return parse_yaml_subset(match.group(1))


def validate_skill_metadata(root, errors):
    path = root / "SKILL.md"
    if not path.is_file():
        errors.append("SKILL.md missing")
        return
    try:
        data = load_profile_text(path.read_text(encoding="utf-8-sig"))
    except Exception as exc:
        errors.append("SKILL.md frontmatter error: {}".format(exc))
        return
    extras = set(data) - SKILL_TOP_LEVEL
    if extras: errors.append("SKILL.md frontmatter has disallowed keys: {}".format(", ".join(sorted(extras))))
    name = data.get("name", "")
    if not isinstance(name, str) or not 3 <= len(name) <= 64 or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name): errors.append("SKILL.md name invalid")
    description = data.get("description", "")
    if not isinstance(description, str) or not 1 <= len(description) <= 1024: errors.append("SKILL.md description must be 1-1024 characters")
    metadata = data.get("metadata")
    required = {"version", "author", "display_name_zh", "display_name_en"}
    if not isinstance(metadata, dict) or set(metadata) != required: errors.append("SKILL.md metadata keys incomplete")
    elif any(not isinstance(value, str) for value in metadata.values()): errors.append("SKILL.md metadata values must be strings")
    elif not SEMVER.fullmatch(metadata.get("version", "")): errors.append("SKILL.md metadata.version must be SemVer")


def main(argv=None):
    parser=argparse.ArgumentParser(); parser.add_argument("--root",type=Path,default=Path(__file__).resolve().parents[1]); parser.add_argument("--previous-ref")
    args=parser.parse_args(argv)
    try: errors=validate(args.root.resolve(),args.previous_ref)
    except Exception as exc: errors=["validator internal error: {}".format(exc)]
    if errors:
        print("Validation failed ({} errors):".format(len(errors)))
        for error in errors: print("- "+error)
        return 1
    print("Validation passed."); return 0

if __name__=="__main__": raise SystemExit(main())
