from __future__ import annotations

import argparse
import importlib.util
import re
import sys
import unicodedata
from pathlib import Path
from urllib.parse import urlparse

STATUSES = ("scaffold", "routing", "research", "complete")
COVERAGE = ("专题级", "导航级", "未覆盖")
REQUIRED_PACK = ("profile.md", "overview.md", "sources.md", "inventory-log.md", "commercial-services-inventory.md", "verification-notes.md")
PROFILE_FIELDS = ("jurisdiction", "jurisdiction_type", "pack_status", "local_layers", "state_specific_laws", "file_variants", "special_regimes")
SHARED_FILES = ("intake-checklists.md", "answer-template.md", "verification-protocol.md", "source-policy.md", "topic-map.md", "style-guide.md")
FORBIDDEN_SHARED = re.compile(r"\b(?:NYC|NY|MTA|PFL|DBL|MCTMT|Yonkers|New\s+York(?:\s+City)?)\b|纽约", re.I)
CHANGING_VALUE = re.compile(r"(?:\$\s?\d|\b\d+(?:\.\d+)?\s?%|\b20\d{2}(?:-\d{2}-\d{2})?\b|\b(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|Jun(?:e)?|Jul(?:y)?|Aug(?:ust)?|Sep(?:tember)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)\s+\d{1,2},?\s+20\d{2}\b)", re.I)
FEDERAL = {"irs.gov", "uscode.house.gov", "ecfr.gov", "fincen.gov", "govinfo.gov", "dol.gov"}


def scalar(value):
    value = value.strip()
    if value in ("[]", "{}"): return [] if value == "[]" else {}
    if value.lower() in ("null", "~"): return None
    if value.lower() == "true": return True
    if value.lower() == "false": return False
    if value.startswith("[") and value.endswith("]"):
        return [scalar(x) for x in value[1:-1].split(",") if x.strip()]
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'": return value[1:-1]
    return value


def parse_yaml_subset(text):
    """Parse the mapping/list/scalar YAML subset used by jurisdiction manifests."""
    lines = []
    for number, raw in enumerate(text.splitlines(), 1):
        if not raw.strip() or raw.lstrip().startswith("#") or raw.strip() in ("---", "..."):
            continue
        indent = len(raw) - len(raw.lstrip(" "))
        if "\t" in raw[:indent + 1]: raise ValueError("tabs are not valid indentation (line {})".format(number))
        lines.append((indent, raw.strip(), number))

    def parse_block(index, indent):
        if index >= len(lines) or lines[index][0] != indent: return {}, index
        is_list = lines[index][1].startswith("- ") or lines[index][1] == "-"
        result = [] if is_list else {}
        while index < len(lines) and lines[index][0] == indent:
            _, content, number = lines[index]
            if is_list:
                if not (content == "-" or content.startswith("- ")): break
                item = content[1:].strip(); index += 1
                if not item:
                    if index < len(lines) and lines[index][0] > indent:
                        child, index = parse_block(index, lines[index][0]); result.append(child)
                    else: result.append(None)
                elif ":" in item and not item.startswith(("'", '"')):
                    key, value = item.split(":", 1); record = {key.strip(): scalar(value) if value.strip() else {}}
                    while index < len(lines) and lines[index][0] > indent:
                        child_indent = lines[index][0]
                        if lines[index][1].startswith("- "):
                            child, index = parse_block(index, child_indent)
                            if record[key.strip()] == {}: record[key.strip()] = child
                            else: record[key.strip()] = child
                            continue
                        child_line = lines[index][1]
                        if ":" not in child_line: raise ValueError("expected mapping at line {}".format(lines[index][2]))
                        child_key, child_value = child_line.split(":", 1); index += 1
                        if child_value.strip(): record[child_key.strip()] = scalar(child_value)
                        elif index < len(lines) and lines[index][0] > child_indent:
                            child, index = parse_block(index, lines[index][0]); record[child_key.strip()] = child
                        else: record[child_key.strip()] = {}
                    result.append(record)
                else: result.append(scalar(item))
            else:
                if content.startswith("- ") or ":" not in content: raise ValueError("expected key/value at line {}".format(number))
                key, value = content.split(":", 1); key = key.strip(); index += 1
                if key in result: raise ValueError("duplicate YAML key {!r} at line {}".format(key, number))
                if value.strip(): result[key] = scalar(value)
                elif index < len(lines) and lines[index][0] > indent:
                    result[key], index = parse_block(index, lines[index][0])
                else: result[key] = {}
        return result, index

    parsed, index = parse_block(0, lines[0][0] if lines else 0)
    if index != len(lines): raise ValueError("invalid indentation near line {}".format(lines[index][2]))
    return parsed


def load_profile(path):
    text = path.read_text(encoding="utf-8")
    match = re.match(r"\A---\s*\n(.*?)\n---(?:\s|$)", text, re.S)
    if not match: raise ValueError("missing YAML frontmatter")
    return parse_yaml_subset(match.group(1))


def normalize(value):
    return re.sub(r"[^a-z0-9\u4e00-\u9fff]+", "", unicodedata.normalize("NFKD", value).casefold())


def read_table(text, header):
    lines = text.splitlines()
    for start, line in enumerate(lines):
        if not line.strip().startswith("|"): continue
        cells = [x.strip() for x in line.strip().strip("|").split("|")]
        if cells != header: continue
        rows = []
        for row_line in lines[start + 1:]:
            if not row_line.strip().startswith("|"): break
            row = [x.strip() for x in row_line.strip().strip("|").split("|")]
            if all(set(x) <= {"-", ":"} for x in row): continue
            rows.append(row)
        return rows
    raise ValueError("missing required table: {}".format(" | ".join(header)))


def check_profile(profile, sid, pack, errors):
    absent = [key for key in PROFILE_FIELDS if key not in profile]
    if absent: errors.append("{}: profile missing required fields: {}".format(sid, ", ".join(absent)))
    if str(profile.get("jurisdiction", "")).lower() != sid: errors.append("{}: jurisdiction must match directory name".format(sid))
    if profile.get("jurisdiction_type") not in ("state", "district"): errors.append("{}: invalid jurisdiction_type".format(sid))
    if profile.get("pack_status") not in STATUSES: errors.append("{}: invalid pack_status".format(sid))
    layers = profile.get("local_layers")
    allowed = {"city-income-tax", "county-income-tax", "local-sales-tax", "local-business-tax", "home-rule-admin", "none"}
    if not isinstance(layers, list) or (not layers and profile.get("pack_status") != "scaffold"): errors.append("{}: local_layers must be a list; researched packs must declare at least one layer".format(sid))
    elif any(layer not in allowed for layer in layers): errors.append("{}: invalid local_layers value".format(sid))
    for field in ("state_specific_laws", "special_regimes"):
        if not isinstance(profile.get(field), list): errors.append("{}: {} must be a list".format(sid, field))
    variants = profile.get("file_variants")
    if not isinstance(variants, dict): errors.append("{}: file_variants must be a mapping".format(sid))
    else:
        for name, filename in variants.items():
            if filename and not (pack / str(filename)).is_file(): errors.append("{}: declared file_variants.{} missing {}".format(sid, name, filename))


def validate(root):
    errors = []
    refs = root / "references"; states = refs / "states"; catalogs = refs / "catalogs"
    if not states.is_dir() or not catalogs.is_dir(): return ["missing references/states or references/catalogs"]
    state_ids = {p.name.lower() for p in states.iterdir() if p.is_dir()}
    catalog_ids = {p.stem.lower() for p in catalogs.glob("*.md")}
    for sid in sorted(catalog_ids - state_ids): errors.append("orphan catalog: {}.md has no pack".format(sid))
    for sid in sorted(state_ids - catalog_ids): errors.append("orphan pack: {} has no catalog".format(sid))
    profiles = {}; catalog_rows = {}
    for sid in sorted(state_ids & catalog_ids):
        pack = states / sid
        absent = [name for name in REQUIRED_PACK if not (pack / name).is_file()]
        if absent:
            errors.append("{}: missing required pack files: {}".format(sid, ", ".join(absent)))
            continue
        try: profile = load_profile(pack / "profile.md")
        except Exception as exc:
            errors.append("{}: invalid profile YAML: {}".format(sid, exc)); continue
        profiles[sid] = profile; check_profile(profile, sid, pack, errors)
        status = profile.get("pack_status")
        cat_path = catalogs / (sid + ".md")
        try:
            rows = read_table(cat_path.read_text(encoding="utf-8"), ["Category", "Topic/service", "Lead authority", "Reference files", "Coverage"])
            catalog_rows[sid] = rows
        except Exception as exc:
            errors.append("{} catalog parse error: {}".format(sid, exc)); rows = []
        seen = {}
        for line_no, row in enumerate(rows, 1):
            if len(row) != 5: errors.append("{} catalog row {} must have five columns".format(sid, line_no)); continue
            topic_key = normalize(row[1])
            if topic_key in seen: errors.append("{} catalog duplicate topic {!r}".format(sid, row[1]))
            seen[topic_key] = line_no
            if row[4] not in COVERAGE: errors.append("{} catalog invalid coverage {!r}".format(sid, row[4]))
            refs_in_row = re.findall(r"`([^`]+\.md)`", row[3])
            if row[3].strip() and not refs_in_row: errors.append("{} catalog row {} has malformed reference paths".format(sid, line_no))
            for reference in refs_in_row:
                target = (refs / reference).resolve()
                try: target.relative_to(pack.resolve())
                except ValueError: errors.append("{} catalog row {} reference escapes pack".format(sid, line_no)); continue
                if not target.is_file(): errors.append("{} catalog row {} references missing file {}".format(sid, line_no, reference))
        if status in ("research", "complete") and rows:
            coverages = {row[4] for row in rows if len(row) == 5}
            if len(coverages) <= 1: errors.append("{} research catalog is homogeneous placeholder".format(sid))
            if all("/ applicable agency" in row[2].lower() for row in rows if len(row) == 5): errors.append("{} catalog uses generic authority placeholder throughout".format(sid))
        if status in STATUSES:
            try:
                inv_rows = read_table((pack / "inventory-log.md").read_text(encoding="utf-8"), ["Page title", "URL", "Access date", "Services observed", "Evidence status"])
                if status == "scaffold" and inv_rows: errors.append("{} scaffold inventory must not claim opened pages".format(sid))
                if status in ("routing", "research", "complete") and not inv_rows: errors.append("{} inventory has no evidence rows".format(sid))
                for n, row in enumerate(inv_rows, 1):
                    if len(row) != 5: errors.append("{} inventory row {} must have five columns".format(sid, n)); continue
                    if status == "scaffold": errors.append("{} scaffold inventory row {} must be removed until an official page is opened".format(sid, n))
                    joined = " ".join(row).lower()
                    if any(token in joined for token in ("待核实", "unverified", "pending", "official agency or business portal entry")):
                        errors.append("{} inventory row {} contains placeholder evidence".format(sid, n))
                    if not row[0].strip() or not re.match(r"https://", row[1]) or not re.search(r"20\d{2}-\d{2}-\d{2}", row[2]) or not row[3].strip():
                        errors.append("{} inventory row {} lacks title, HTTPS URL, access date or observed services".format(sid, n))
                    if row[4].lower() != "verified": errors.append("{} inventory row {} evidence status must be verified".format(sid, n))
            except Exception as exc: errors.append("{} inventory parse error: {}".format(sid, exc))
        for file in pack.glob("*.md"):
            text = file.read_text(encoding="utf-8")
            for n, line in enumerate(text.splitlines(), 1):
                if CHANGING_VALUE.search(line) and not re.search(r"观察值|访问日期|示例，须核对当年数据", line): errors.append("{}:{}:{} possible hard-coded amount/rate/date".format(sid, file.name, n))
        try:
            census_text = (pack / "commercial-services-inventory.md").read_text(encoding="utf-8")
            evidence = read_table(census_text, ["Category", "Provider", "Parent", "Page title", "URL", "Access date", "Service evidence", "Status"])
            summary = read_table(census_text, ["Category", "Verified independent providers", "Classification"])
            parents = set(); verified_counts = {}
            for n, row in enumerate(evidence, 1):
                if len(row) != 8: errors.append("{} commercial row {} must have eight columns".format(sid, n)); continue
                if status == "scaffold": errors.append("{} scaffold commercial evidence row {} must be removed until verified".format(sid, n))
                if row[7].lower() not in ("verified", "unverified", "pending"): errors.append("{} commercial row {} has invalid evidence status".format(sid, n))
                if not re.fullmatch(r"https?://[^\s]+", row[4]): errors.append("{} commercial row {} URL must be a real link".format(sid, n))
                if row[7].lower() != "verified": continue
                if not row[1].strip() or not row[2].strip() or not row[3].strip() or not re.search(r"20\d{2}-\d{2}-\d{2}", row[5]) or not row[6].strip(): errors.append("{} commercial row {} lacks provider, parent, page title, access date or service evidence".format(sid, n))
                key = (row[0].casefold(), normalize(row[2]))
                if key in parents: errors.append("{} commercial duplicate parent brand in category: {}".format(sid, row[1]))
                parents.add(key)
                if row[7].lower() == "verified": verified_counts[row[0]] = verified_counts.get(row[0], 0) + 1
            for n, row in enumerate(summary, 1):
                if len(row) != 3: errors.append("{} commercial summary row {} must have three columns".format(sid, n)); continue
                try: count = int(row[1])
                except ValueError: errors.append("{} commercial summary row {} count must be integer".format(sid, n)); continue
                if count != verified_counts.get(row[0], 0): errors.append("{} commercial count mismatch for {}".format(sid, row[0]))
                if count < 20 and not re.search(r"below|under|pending|unverified|未达|低于|待核", row[2], re.I) and re.search(r"\bmajor\b|主要服务类别", row[2], re.I): errors.append("{} category below 20 labeled major: {}".format(sid, row[0]))
                if count >= 20 and "major" not in row[2].lower() and "主要" not in row[2]: errors.append("{} category meets threshold but classification missing major: {}".format(sid, row[0]))
            if status == "complete":
                if not summary: errors.append("{} complete pack lacks commercial category census".format(sid))
                if not rows: errors.append("{} complete pack lacks catalog topics".format(sid))
                for row in rows:
                    if len(row) == 5 and row[4] == "未覆盖": errors.append("{} complete pack has uncovered catalog topic: {}".format(sid, row[1]))
        except Exception as exc: errors.append("{} commercial census parse error: {}".format(sid, exc))
        for topic_file in pack.glob("*.md"):
            if topic_file.name in {"profile.md", "sources.md", "inventory-log.md", "commercial-services-inventory.md"}: continue
            text = topic_file.read_text(encoding="utf-8")
            if "Known pitfalls" not in text: errors.append("{} missing Known pitfalls in {}".format(sid, topic_file.name))
            if "Recommended second-source type" not in text and "Recommended second-source types" not in text: errors.append("{} missing Recommended second-source type in {}".format(sid, topic_file.name))
            if status == "complete" and topic_file.name != "overview.md" and len(re.findall(r"https://", text)) < 3: errors.append("{} complete topic {} needs three official deep links".format(sid, topic_file.name))
    registry_path = refs / "jurisdictions.yaml"
    registry_ids = set()
    jurisdiction_names = []
    try:
        registry = parse_yaml_subset(registry_path.read_text(encoding="utf-8"))
        entries = registry.get("jurisdictions")
        if not isinstance(entries, list): raise ValueError("jurisdictions must be a list")
        for entry in entries:
            if not isinstance(entry, dict): errors.append("jurisdiction registry entry must be a mapping"); continue
            jid = str(entry.get("id", "")).lower()
            jurisdiction_names.append(str(entry.get("name", "")))
            if jid in registry_ids: errors.append("duplicate jurisdiction registry id: {}".format(jid))
            registry_ids.add(jid)
            if not re.fullmatch(r"[a-z]{2}", jid) or not entry.get("name") or entry.get("type") not in ("state", "district") or entry.get("pack_status") not in STATUSES: errors.append("invalid jurisdiction registry entry: {}".format(entry))
            if jid in profiles and profiles[jid].get("pack_status") != entry.get("pack_status"): errors.append("{} registry/profile pack_status mismatch".format(jid))
        if len(registry_ids) != 51: errors.append("jurisdiction registry must have 51 unique entries; found {}".format(len(registry_ids)))
        districts = [entry for entry in entries if isinstance(entry, dict) and entry.get("type") == "district"]
        if len(districts) != 1 or str(districts[0].get("id", "")).lower() != "dc": errors.append("jurisdiction registry must contain 50 states and DC as the sole district")
        for sid in sorted((state_ids | catalog_ids) - registry_ids): errors.append("{} is missing from jurisdiction registry".format(sid))
    except Exception as exc: errors.append("jurisdictions.yaml parse error: {}".format(exc))
    for filename in SHARED_FILES:
        path = refs / filename
        if path.is_file():
            text = path.read_text(encoding="utf-8")
            if FORBIDDEN_SHARED.search(text) or any(re.search(r"\b{}\b".format(re.escape(name)), text, re.I) for name in jurisdiction_names if name): errors.append("shared file contains state-specific terms: {}".format(path.relative_to(root)))
    for filename in ("SKILL.md", "README.md"):
        path = root / filename
        if path.is_file():
            text = path.read_text(encoding="utf-8")
            if re.search(r"\b(?:NY|MA|NJ|TX|PA|WA|IL|CA|FL|DC)(?:\s*[,/|]\s*(?:NY|MA|NJ|TX|PA|WA|IL|CA|FL|DC))+", text, re.I): errors.append("{} must reference the generated index instead of listing jurisdictions".format(filename))
            if filename == "SKILL.md":
                description = re.search(r"^description:.*$", text, re.M)
                if description and re.search(r"\b(?:NY|MA|NJ|TX|PA|WA|IL|CA|FL|DC)\b", description.group(0), re.I): errors.append("SKILL.md description contains jurisdiction abbreviations")
    # Reuse the existing index checks only when pack structure exists; exceptions become collected errors.
    if not any("missing required pack files" in error or error.startswith("orphan") for error in errors):
        try:
            spec = importlib.util.spec_from_file_location("build_topic_index", root / "scripts" / "build-topic-index.py")
            module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
            module.ROOT = root; module.REFERENCES = refs; module.CATALOGS = catalogs; module.OUTPUT = refs / "topic-catalog.md"
            for catalog in sorted(catalogs.glob("*.md")):
                _, _, found = module.inspect_catalog(catalog); errors.extend(found)
        except Exception as exc: errors.append("existing catalog checks failed: {}".format(exc))
    return errors


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args(argv)
    try: errors = validate(args.root.resolve())
    except Exception as exc: errors = ["validator internal error: {}".format(exc)]
    if errors:
        print("Validation failed ({} errors):".format(len(errors)))
        for error in errors: print("- " + error)
        return 1
    print("Validation passed.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
