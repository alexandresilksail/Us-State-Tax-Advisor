from __future__ import annotations

import importlib.util
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REFERENCES = ROOT / "references"
OUTPUT = REFERENCES / "topic-catalog.md"
STATUSES = ("专题级", "导航级", "未覆盖")


def rows_from_catalog(path: Path):
    rows = []
    started = False
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        if not line.lstrip().startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if not started:
            started = "Coverage" in cells
            continue
        if all(set(cell) <= {"-", ":"} for cell in cells):
            continue
        if len(cells) != 5:
            raise ValueError(f"{path.name}: catalog row must have five cells")
        rows.append(cells)
    if not started:
        raise ValueError(f"{path.name}: catalog table missing")
    return rows


def inspect_catalog(path: Path):
    rows = rows_from_catalog(path)
    counts = Counter(row[4] for row in rows if len(row) == 5)
    return len(rows), counts, []


def main() -> int:
    spec = importlib.util.spec_from_file_location("validate", ROOT / "scripts" / "validate.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    registry = module.parse_yaml_subset((REFERENCES / "jurisdictions.yaml").read_text(encoding="utf-8-sig"))
    jurisdictions = registry.get("jurisdictions", [])
    ids = {item["id"] for item in jurisdictions}
    errors = []
    for catalog in sorted((REFERENCES / "catalogs").glob("*.md")):
        if catalog.stem not in ids:
            errors.append(f"orphan catalog: {catalog.name}")
    for pack in sorted((REFERENCES / "states").iterdir()):
        if pack.is_dir() and pack.name not in ids:
            errors.append(f"orphan pack: {pack.name}")
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1

    lines = [
        "# Jurisdiction Topic Index", "",
        "Generated from the jurisdiction registry; the registry is the source for all 51 rows.", "",
        "## Coverage states", "",
        "- **专题级**: substantive topic guidance and at least three opened official deep links are logged; verify again when answering.",
        "- **导航级**: keywords or agency entry points exist, but topic treatment is incomplete.",
        "- **未覆盖**: no topic-specific treatment; provide only general research directions and disclose the limitation.", "",
        "## Machine checks", "",
        "The generator validates existing catalogs and emits a row for every registry entry. Scaffold jurisdictions need no pack or catalog; they appear as unsupported.", "",
        "## Jurisdiction packs and counts", "",
        "| Jurisdiction | Catalog | Topics | 专题级 | 导航级 | 未覆盖 | Pack | Status |",
        "|---|---|---:|---:|---:|---:|---|---|",
    ]
    totals = Counter()
    total_topics = 0
    for item in sorted(jurisdictions, key=lambda value: value["id"]):
        sid = item["id"]
        status = item["pack_status"]
        catalog = REFERENCES / "catalogs" / f"{sid}.md"
        counts = Counter()
        topic_count = 0
        if status != "scaffold":
            if not catalog.is_file():
                print(f"{sid}: missing catalog", file=sys.stderr)
                return 1
            topic_rows = rows_from_catalog(catalog)
            topic_count = len(topic_rows)
            for row in topic_rows:
                if row[4] not in STATUSES:
                    print(f"{sid}: invalid coverage {row[4]!r}", file=sys.stderr)
                    return 1
                counts[row[4]] += 1
            catalog_link = f"[`catalogs/{sid}.md`](catalogs/{sid}.md)"
            pack_link = f"[`states/{sid}/`](states/{sid}/)"
        else:
            catalog_link = "尚未支持"
            pack_link = "—"
        total_topics += topic_count
        totals.update(counts)
        lines.append(
            f"| {sid.upper()} | {catalog_link} | {topic_count} | {counts['专题级']} | "
            f"{counts['导航级']} | {counts['未覆盖']} | {pack_link} | {status} |"
        )
    lines.append(f"| **Total** | {len(jurisdictions)} jurisdictions | {total_topics} | {totals['专题级']} | {totals['导航级']} | {totals['未覆盖']} | — | — |")
    OUTPUT.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print(f"Generated {OUTPUT.relative_to(ROOT)}: {len(jurisdictions)} jurisdictions, {total_topics} topics")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"Index generation failed: {exc}", file=sys.stderr)
        raise SystemExit(1)
