from __future__ import annotations

import argparse
import importlib.util
import random
import tempfile
from pathlib import Path


def load_module(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise ValueError("could not load {}".format(path))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def normalize(value):
    return " ".join(str(value or "").casefold().split())


def row_services(value):
    return [part.strip() for part in value.split(";") if part.strip() and part.strip().lower() != "single-service"]


def run(root, sample_size=3, timeout=20):
    validator = load_module(root / "scripts" / "validate.py", "sample_validator")
    capture_tool = load_module(root / "scripts" / "capture-evidence.py", "sample_capture")
    registry = validator.parse_yaml_subset((root / "references" / "jurisdictions.yaml").read_text(encoding="utf-8-sig"))
    selected = []
    rng = random.SystemRandom()
    for entry in registry.get("jurisdictions", []):
        sid = str(entry.get("id", "")).lower()
        if entry.get("pack_status") == "scaffold":
            continue
        pack = root / "references" / "states" / sid
        try:
            profile = validator.load_profile(pack / "profile.md")
            if profile.get("evidence_schema_version") != 2:
                continue
            rows = validator.read_table((pack / "inventory-log.md").read_text(encoding="utf-8-sig"), validator.INVENTORY_HEADER_V2)
        except Exception:
            continue
        verified = [row for row in rows if len(row) == 7 and row[5].lower() == "verified"]
        selected.extend((sid, row) for row in rng.sample(verified, min(sample_size, len(verified))))

    details = []
    successful = 0
    title_mismatches = 0
    missing_services = 0
    with tempfile.TemporaryDirectory(prefix="recapture-sample-") as temp:
        temp_root = Path(temp)
        for sid, row in selected:
            category, old_title, url, _access_date, services, _status, _capture_id = row
            fresh = capture_tool.capture(url, sid, category, temp_root, timeout=timeout)
            succeeded = fresh.get("capture_status") == "captured"
            successful += int(succeeded)
            title_matches = succeeded and normalize(old_title) == normalize(fresh.get("page_title"))
            if not title_matches:
                title_mismatches += 1
            new_terms = validator.capture_services(fresh)
            absent = [service for service in row_services(services) if normalize(service) not in new_terms]
            if not succeeded:
                absent = row_services(services)
            missing_services += len(absent)
            details.append((sid, url, fresh.get("capture_status", "error"), old_title, fresh.get("page_title", ""), absent))
    lines = [
        "# Verified URL recapture sample",
        "",
        "- Sampled URLs: {}".format(len(selected)),
        "- Successful recaptures: {}".format(successful),
        "- Title mismatches: {}".format(title_mismatches),
        "- Missing service items: {}".format(missing_services),
        "",
        "| Jurisdiction | Capture status | Prior title | Current title | Missing service items | URL |",
        "|---|---|---|---|---:|---|",
    ]
    for sid, url, status, old_title, new_title, absent in details:
        lines.append("| {} | {} | {} | {} | {} | {} |".format(sid.upper(), status, old_title.replace("|", "\\|"), new_title.replace("|", "\\|"), len(absent), url))
    return "\n".join(lines) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description="Recapture a random sample of verified schema-2 evidence URLs.")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1], help=argparse.SUPPRESS)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--sample-size", type=int, default=3)
    parser.add_argument("--timeout", type=int, default=20)
    args = parser.parse_args(argv)
    try:
        report = run(args.root.resolve(), args.sample_size, args.timeout)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(report, encoding="utf-8", newline="\n")
        print(report, end="")
    except Exception as exc:
        print("Recapture sample failed: {}".format(exc))
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
