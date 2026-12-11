from __future__ import annotations

import re
import sys
import unicodedata
from urllib.parse import urlparse
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REFERENCES = ROOT / "references"
CATALOGS = REFERENCES / "catalogs"
OUTPUT = REFERENCES / "topic-catalog.md"
STATUSES = ("专题级", "导航级", "未覆盖")


def split_row(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def normalize_topic(value: str) -> str:
    value = unicodedata.normalize("NFKD", value).casefold()
    return re.sub(r"[^a-z0-9\u4e00-\u9fff]+", "", value)


def inspect_catalog(path: Path) -> tuple[int, Counter[str], list[str]]:
    rows = []
    issues = []
    pack_root = REFERENCES / "states" / path.stem.lower()
    for required in ("profile.md", "overview.md", "sources.md", "inventory-log.md", "commercial-services-inventory.md", "verification-notes.md"):
        if not (pack_root / required).is_file():
            issues.append(f"{path.name}: missing required pack file states/{path.stem.lower()}/{required}")
    table_started = False
    for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if not line.lstrip().startswith("|"):
            continue
        cells = split_row(line)
        if not table_started:
            if "Coverage" in cells:
                expected = ["Category", "Topic/service", "Lead authority", "Reference files", "Coverage"]
                if cells != expected:
                    issues.append(f"{path.name}:{line_number}: expected catalog header {expected!r}")
                table_started = True
            continue
        if all(set(cell) <= {"-", ":"} for cell in cells):
            continue
        if len(cells) != 5:
            issues.append(f"{path.name}:{line_number}: expected 5 cells, found {len(cells)}")
            continue
        rows.append((line_number, cells))
    if not table_started:
        issues.append(f"{path.name}: no table with a Coverage column")
    counts = Counter()
    seen_topics = {}
    for line_number, cells in rows:
        normalized = normalize_topic(cells[1])
        if normalized in seen_topics:
            issues.append(f"{path.name}:{line_number}: duplicate topic {cells[1]!r}; first seen on line {seen_topics[normalized]}")
        else:
            seen_topics[normalized] = line_number
        status = cells[-1]
        if status not in STATUSES:
            issues.append(f"{path.name}:{line_number}: invalid coverage status {status!r}")
        else:
            counts[status] += 1
        for reference in re.findall(r"`([^`]+\.md)`", cells[3]):
            target = (REFERENCES / reference).resolve()
            try:
                target.relative_to(pack_root.resolve())
            except ValueError:
                issues.append(f"{path.name}:{line_number}: reference escapes its jurisdiction pack: {reference}")
                continue
            if not target.is_file():
                issues.append(f"{path.name}:{line_number}: missing reference {reference}")
    source_text = (pack_root / "sources.md").read_text(encoding="utf-8")
    allowed_domains = {(urlparse(url).hostname or "").lower().removeprefix("www.") for url in re.findall(r"https?://[^\s)\]>]+", source_text)}
    federal_domains = {"irs.gov", "uscode.house.gov", "ecfr.gov", "fincen.gov", "govinfo.gov", "dol.gov"}
    inventory_text = (pack_root / "inventory-log.md").read_text(encoding="utf-8")
    for markdown_file in sorted(pack_root.glob("*.md")):
        if markdown_file.name in {"commercial-services-inventory.md", "inventory-log.md"}:
            continue
        for url in re.findall(r"https?://[^\s)\]>]+", markdown_file.read_text(encoding="utf-8")):
            host = (urlparse(url.rstrip(".,;" )).hostname or "").lower()
            host = host.removeprefix("www.")
            if host and not any(host == domain.lower().removeprefix("www.") or host.endswith("." + domain.lower().removeprefix("www.")) for domain in allowed_domains | federal_domains):
                issues.append(f"{markdown_file.relative_to(ROOT)}: URL host {host!r} is not in the jurisdiction or federal source allowlist")
    commercial_file = pack_root / "commercial-services-inventory.md"
    commercial_text = commercial_file.read_text(encoding="utf-8")
    census_rows = re.findall(r"^\| ([^|]+) \| (\d+) evidenced \| ([^|]+) \| ([^|]+) \|$", commercial_text, re.M)
    evidence_section = commercial_text.split("## Provider evidence log", 1)[-1]
    evidence_rows = [line for line in evidence_section.splitlines() if line.startswith("| ") and "---" not in line and "No provider pages" not in line]
    for category, reported, status, reference in census_rows:
        evidence_count = sum(1 for line in evidence_rows if line.startswith("| " + category + " |"))
        if evidence_count != int(reported):
            issues.append(f"{commercial_file.relative_to(ROOT)}: {category!r} reports {reported} providers but has {evidence_count} evidence rows")
    logged_link_dates = {}
    for line in inventory_text.splitlines():
        for url in re.findall(r"https?://[^\s)\]>]+", line):
            logged_link_dates[url.rstrip(".,;")] = bool(re.search(r"20\d{2}-\d{2}-\d{2}", line))
    for topic_file in sorted(pack_root.glob("*.md")):
        if topic_file.name in {"profile.md", "sources.md", "inventory-log.md", "commercial-services-inventory.md", "verification-notes.md", "overview.md"}:
            continue
        text = topic_file.read_text(encoding="utf-8")
        if "Known pitfalls" not in text:
            issues.append(f"{topic_file.relative_to(ROOT)}: missing Known pitfalls")
        if "Recommended second-source" not in text:
            issues.append(f"{topic_file.relative_to(ROOT)}: missing Recommended second-source type")
        for line_number, line in enumerate(text.splitlines(), start=1):
            if re.search(r"(?:\$\s?\d|\b\d+(?:\.\d+)?%|\b20\d{2}-\d{2}-\d{2}\b|\b\d+\s+(?:calendar\s+)?days?\b)", line, re.I) and not re.search(r"观察值|访问日期|accessed|verified|tax-year|current-year|示例，须核对当年数据", line):
                issues.append(f"{topic_file.relative_to(ROOT)}:{line_number}: possible hard-coded changing value; mark as an observation or remove")
        if any(cells[-1] == "专题级" and topic_file.name in cells[3] for _, cells in rows):
            chapter_urls = set(re.findall(r"https?://[^\s)\]>]+", text))
            opened = sum(1 for url in chapter_urls if logged_link_dates.get(url.rstrip(".,;")))
            if opened < 3:
                issues.append(f"{topic_file.relative_to(ROOT)}: 专题级 requires 3 dated official deep links in inventory-log.md")
    return len(rows), counts, issues


def main() -> int:
    catalogs = sorted(CATALOGS.glob("*.md"))
    if not catalogs:
        print(f"No jurisdiction catalogs found in {CATALOGS}", file=sys.stderr)
        return 1
    results = []
    issues = []
    for catalog in catalogs:
        topic_count, counts, found_issues = inspect_catalog(catalog)
        results.append((catalog, topic_count, counts))
        issues.extend(found_issues)
    if issues:
        print("Catalog validation failed:", file=sys.stderr)
        print("\n".join(f"- {issue}" for issue in issues), file=sys.stderr)
        return 1
    lines = [
        "# Jurisdiction Topic Index",
        "",
        "Generated by `python scripts/build-topic-index.py`. Edit catalogs under `catalogs/`, then regenerate; do not add topic rows here.",
        "",
        "## Coverage states",
        "",
        "- **专题级**: substantive topic guidance and at least three opened official deep links are logged; live answer-time verification is still required.",
        "- **导航级**: keywords or an agency entry point exist, but topic treatment is incomplete or lacks sufficient verified deep links.",
        "- **未覆盖**: no topic-specific treatment; provide only general research directions and disclose the limitation.",
        "",
        "## Machine checks",
        "",
        "The generator scans `catalogs/*.md`, checks each jurisdiction pack spine, validates the five-column schema and status values, ensures each topic reference exists inside its own jurisdiction pack, and calculates counts. A failed check leaves this index unchanged.",
        "",
        "## Jurisdiction packs and counts",
        "",
        "| Jurisdiction | Catalog | Topics | 专题级 | 导航级 | 未覆盖 | Pack |",
        "|---|---|---:|---:|---:|---:|---|",
    ]
    totals = Counter()
    all_topics = 0
    for catalog, topic_count, counts in results:
        key = catalog.stem.lower()
        all_topics += topic_count
        for status in STATUSES:
            totals[status] += counts[status]
        lines.append(
            f"| {key.upper()} | [`catalogs/{catalog.name}`](catalogs/{catalog.name}) | {topic_count} | "
            f"{counts['专题级']} | {counts['导航级']} | {counts['未覆盖']} | [`states/{key}/`](states/{key}/) |"
        )
    lines.extend([
        f"| **Total** | {len(results)} jurisdictions | {all_topics} | {totals['专题级']} | {totals['导航级']} | {totals['未覆盖']} | — |",
        "",
    ])
    OUTPUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"Generated {OUTPUT.relative_to(ROOT)}: {len(results)} jurisdictions, {all_topics} topics")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
