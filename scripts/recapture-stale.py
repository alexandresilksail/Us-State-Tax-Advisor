from __future__ import annotations

import argparse
import importlib.util
import json
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path


def load_capture_module(root):
    spec = importlib.util.spec_from_file_location("recapture_capture", root / "scripts" / "capture-evidence.py")
    if spec is None or spec.loader is None:
        raise ValueError("capture-evidence.py unavailable")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def is_stale(item):
    text = " ".join(str(value) for value in (
        item.get("block_signals", []), item.get("error", ""), item.get("robots_status", "")
    )).casefold()
    anti_bot = item.get("capture_status") == "blocked" and any(
        term in text for term in ("cloudflare", "akamai", "imperva", "perimeterx", "challenge", "captcha")
    )
    robots_failure = item.get("capture_status") == "blocked" and (
        "robots.txt could not be checked" in text or "robots.txt unavailable with http 403" in text
    )
    missing_snapshot = item.get("capture_status") == "captured" and not item.get("response_snapshot")
    empty_capture = item.get("capture_status") == "captured" and not (
        item.get("links") or item.get("headings") or item.get("page_title") or item.get("h1")
    )
    return anti_bot or robots_failure or missing_snapshot or empty_capture


def collect(root):
    by_url = {}
    for path in sorted((root / "evidence" / "raw").glob("*/*.json")):
        try:
            item = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if item.get("superseded_by") or not item.get("requested_url") or not is_stale(item):
            continue
        by_url.setdefault(item["requested_url"], []).append((path, item))
    return by_url


def main(argv=None):
    parser = argparse.ArgumentParser(description="Re-capture stale evidence and supersede the prior records.")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--timeout", type=float, default=8)
    args = parser.parse_args(argv)
    root = args.root.resolve()
    capture_module = load_capture_module(root)
    candidates = collect(root)
    print("candidate_urls\t{}\ncandidate_records\t{}".format(len(candidates), sum(len(v) for v in candidates.values())))
    if args.dry_run:
        return 0
    results = {"captured": 0, "blocked": 0, "no-content": 0, "http-error": 0, "error": 0}
    def recapture_one(pair):
        url, old_rows = pair
        old_path, old = old_rows[0]
        item = capture_module.capture(url, old.get("jurisdiction", old_path.parent.name), old.get("category", "unknown"), root, timeout=args.timeout)
        new_id = item.get("capture_id")
        for path, previous in old_rows:
            previous["superseded_by"] = new_id
            path.write_text(json.dumps(previous, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        status = item.get("capture_status", "error")
        return old.get("jurisdiction", old_path.parent.name), status, url
    with ThreadPoolExecutor(max_workers=2) as executor:
        futures = [executor.submit(recapture_one, pair) for pair in sorted(candidates.items())]
        for future in as_completed(futures):
            sid, status, url = future.result()
            results[status] = results.get(status, 0) + 1
            print("{}\t{}\t{}".format(sid, status, url), flush=True)
    print("summary\t{}".format(json.dumps(results, ensure_ascii=False, sort_keys=True)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
