from __future__ import annotations

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main(argv=None):
    parser = argparse.ArgumentParser(description="Create an empty jurisdiction scaffold only when preparing it to enter routing.")
    parser.add_argument("--state", required=True, help="lowercase jurisdiction id from references/jurisdictions.yaml")
    args = parser.parse_args(argv)
    sid = args.state.lower()
    refs = ROOT / "references"
    try:
        import importlib.util
        spec = importlib.util.spec_from_file_location("validate", ROOT / "scripts" / "validate.py")
        module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
        registry = module.parse_yaml_subset((refs / "jurisdictions.yaml").read_text(encoding="utf-8"))
    except Exception as exc:
        print("Cannot read jurisdiction registry: {}".format(exc)); return 1
    entries = {str(item.get("id", "")).lower(): item for item in registry.get("jurisdictions", []) if isinstance(item, dict)}
    if sid not in entries:
        print("Unknown jurisdiction id: {}".format(sid)); return 1
    if entries[sid].get("pack_status") != "scaffold":
        print("Refusing: registry status for {} is not scaffold.".format(sid)); return 1
    pack = refs / "states" / sid
    catalog = refs / "catalogs" / (sid + ".md")
    if pack.exists() or catalog.exists():
        print("Refusing: target pack or catalog already exists: {}".format(sid)); return 1
    name = str(entries[sid].get("name", "待核实"))
    jtype = entries[sid].get("type", "state")
    files = {
        "profile.md": "---\njurisdiction: {}\njurisdiction_type: {}\npack_status: scaffold\nevidence_schema_version: 2\nlocal_layers: []\nstate_specific_laws: []\nfile_variants:\n  local_layer: null\n  intake_extra: null\nspecial_regimes: []\nleak_terms: []\n---\n\n# Scaffold\n\n待核实。\n".format(sid, jtype),
        "overview.md": "# {} Overview\n\n待核实。\n\n## Known pitfalls\n待核实。\n\n## Recommended second-source type\n待核实。\n".format(name),
        "sources.md": "# {} Sources\n\n| Domain | Authority type | Entry URL | Why official |\n|---|---|---|---|\n\n待核实。未验证官方来源。\n".format(name),
        "inventory-log.md": "# {} Official Inventory\n\nStatus: scaffold; no pages recorded.\n\n| Category | Page title | URL | Access date | Services observed | Evidence status | Capture ID |\n|---|---|---|---|---|---|---|\n".format(name),
        "commercial-services-inventory.md": "# {} Commercial Services\n\nStatus: scaffold; no provider evidence recorded.\n\n## Category summary\n\n| Category | Verified independent providers | Classification |\n|---|---:|---|\n\n## Provider evidence log\n\n| Category | Provider | Parent | Page title | URL | Access date | Service evidence | Status |\n|---|---|---|---|---|---|---|---|\n".format(name),
        "verification-notes.md": "# {} Verification Notes\n\n## Known pitfalls\n待核实。\n\n## Recommended second-source type\n待核实。\n".format(name),
    }
    pack.mkdir(parents=True)
    try:
        for filename, content in files.items(): (pack / filename).write_text(content, encoding="utf-8")
        # Empty catalog preserves the required one-to-one directory/index relationship without inventing topics.
        catalog.write_text("# {} Topic Catalog\n\n| Category | Topic/service | Lead authority | Reference files | Coverage |\n|---|---|---|---|---|\n".format(name), encoding="utf-8")
    except Exception as exc:
        print("Scaffold creation failed: {}".format(exc)); return 1
    print("Created scaffold for {}. Add evidence only after opening official inventory pages; this scaffold is not answerable.".format(sid))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
