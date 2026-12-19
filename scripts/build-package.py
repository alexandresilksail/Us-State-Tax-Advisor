from __future__ import annotations

import argparse
import importlib.util
import re
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def load_validator():
    spec = importlib.util.spec_from_file_location("validate", ROOT / "scripts" / "validate.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

def rewrite(text, sid=""):
    if sid:
        text = re.sub(r"references/states/" + re.escape(sid) + r"/[^)`\s]+", f"references/states/{sid}.md", text)
        text = re.sub(r"references/catalogs/" + re.escape(sid) + r"\.md", "references/topic-catalog.md", text)
    text = re.sub(r"references/states/<jurisdiction>/profile\.md", "references/states/<id>.md", text)
    text = re.sub(r"references/states/<jurisdiction>/[^)`\s]+", "references/states/<id>-topics.md", text)
    text = re.sub(r"references/catalogs/<jurisdiction>\.md", "references/topic-catalog.md", text)
    text = re.sub(r"`states/<jurisdiction>/`", "`states/`", text)
    text = re.sub(r"catalogs/[a-z]{2}\.md", "topic-catalog.md", text)
    text = re.sub(r"states/[a-z]{2}/", "states/", text)
    return text

def strip_dev_only(text):
    return re.sub(r"<!--\s*dev-only\s*-->.*?<!--\s*/dev-only\s*-->\s*", "", text, flags=re.S | re.I)

def strip_capture_columns(text):
    output = []
    capture_index = None
    for line in text.splitlines():
        if line.lstrip().startswith("|"):
            cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
            if "Capture ID" in cells:
                capture_index = cells.index("Capture ID")
                cells.pop(capture_index)
                line = "| " + " | ".join(cells) + " |"
            elif capture_index is not None and len(cells) > capture_index:
                cells.pop(capture_index)
                line = "| " + " | ".join(cells) + " |"
        else:
            capture_index = None
        output.append(line)
    return "\n".join(output)

def rewrite_reference(text, sid, kind):
    text = strip_dev_only(text)
    core = {"profile.md", "overview.md", "sources.md"}
    evidence = {"inventory-log.md", "commercial-services-inventory.md", "verification-notes.md"}

    def target_for(filename):
        filename = filename.lower()
        if filename in core:
            return f"references/states/{sid}.md"
        if filename in evidence:
            return f"references/states/{sid}-evidence.md"
        return f"references/states/{sid}-topics.md"

    def replace_state(match):
        return target_for(match.group("file"))

    state_pattern = rf"(?:references/)?states/{re.escape(sid)}/(?P<file>[^)`\s]+)"
    text = re.sub(state_pattern, replace_state, text)
    text = re.sub(rf"(?:references/)?catalogs/{re.escape(sid)}\.md", "references/topic-catalog.md", text)
    text = re.sub(r"references/states/<jurisdiction>/profile\.md", "references/states/<id>.md", text)
    text = re.sub(r"references/states/<jurisdiction>/[^)`\s]+", "references/states/<id>-topics.md", text)
    text = re.sub(r"references/catalogs/<jurisdiction>\.md", "references/topic-catalog.md", text)
    text = re.sub(r"`states/<jurisdiction>/`", "`states/`", text)
    text = re.sub(r"catalogs/[a-z]{2}\.md", "topic-catalog.md", text)
    text = re.sub(r"states/[a-z]{2}/", "states/", text)
    return text

def compile_pack(sid, pack, out):
    core = {"profile.md", "overview.md", "sources.md"}
    evidence = {"inventory-log.md", "commercial-services-inventory.md", "verification-notes.md"}
    files = sorted(pack.glob("*.md"))
    topics = [path for path in files if path.name not in core | evidence]
    catalog = ROOT / "references" / "catalogs" / f"{sid}.md"
    catalog_text = catalog.read_text(encoding="utf-8-sig") if catalog.is_file() else ""
    core_parts = []
    for path in files:
        if path.name not in core: continue
        content = path.read_text(encoding="utf-8-sig")
        if path.name == "profile.md":
            content = re.sub(r"(?m)^evidence_(?:schema_version|provenance):.*\n", "", content)
        core_parts.append(rewrite_reference(content, sid, "core"))
    core_text = "\n\n".join(core_parts)
    topic_text = f"## Topic catalog\n\n{rewrite_reference(catalog_text, sid, 'topic')}\n\n" + "\n\n".join(f"## Topic: {path.stem}\n\n{rewrite_reference(path.read_text(encoding='utf-8-sig'), sid, 'topic')}" for path in topics)
    evidence_parts = []
    for name in sorted(evidence):
        source = pack / name
        if not source.is_file(): continue
        content = source.read_text(encoding="utf-8-sig")
        if name == "inventory-log.md": content = strip_capture_columns(content)
        evidence_parts.append(rewrite_reference(content, sid, "evidence"))
    evidence_text = "\n\n".join(evidence_parts)
    (out / f"{sid}.md").write_text(core_text + "\n", encoding="utf-8")
    (out / f"{sid}-topics.md").write_text(topic_text + "\n", encoding="utf-8")
    (out / f"{sid}-evidence.md").write_text(evidence_text + "\n", encoding="utf-8")

def main(argv=None):
    parser = argparse.ArgumentParser(description="Build the runtime ZIP for the skill.")
    parser.add_argument("--version")
    parser.add_argument("--output-dir", type=Path, default=ROOT / "dist")
    args = parser.parse_args(argv)
    refs = ROOT / "references"
    module = load_validator()
    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8-sig")
    metadata = module.load_profile_text(skill).get("metadata", {})
    version = args.version or str(metadata.get("version", "0.0.0"))
    if not re.fullmatch(r"(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)", version): raise SystemExit("version must be SemVer")
    registry = module.parse_yaml_subset((refs / "jurisdictions.yaml").read_text(encoding="utf-8-sig"))
    statuses = {item["id"]: item["pack_status"] for item in registry["jurisdictions"]}
    args.output_dir.mkdir(parents=True, exist_ok=True)
    zip_path = args.output_dir / f"us-state-tax-advisor-{version}.zip"
    with tempfile.TemporaryDirectory() as temp:
        staging = Path(temp)
        (staging / "SKILL.md").write_text(strip_dev_only(rewrite(skill)), encoding="utf-8")
        runtime = staging / "references"; runtime.mkdir()
        names = ("intake-checklists.md", "answer-template.md", "source-policy.md", "verification-protocol.md", "style-guide.md", "topic-map.md", "state-pack-template.md", "jurisdictions.yaml", "topic-catalog.md")
        for name in names:
            source = refs / name
            if source.is_file(): (runtime / name).write_text(strip_dev_only(rewrite(source.read_text(encoding="utf-8-sig"))), encoding="utf-8")
        states = runtime / "states"; states.mkdir()
        for sid, status in statuses.items():
            if status != "scaffold":
                pack = refs / "states" / sid
                if not pack.is_dir(): raise SystemExit(f"missing non-scaffold pack: {sid}")
                compile_pack(sid, pack, states)
        if zip_path.exists(): zip_path.unlink()
        with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as archive:
            for path in sorted(staging.rglob("*")):
                if path.is_file(): archive.write(path, path.relative_to(staging).as_posix())
    print(f"Built {zip_path} ({zip_path.stat().st_size} bytes)")
    return 0

if __name__ == "__main__":
    try: raise SystemExit(main())
    except Exception as exc:
        print(f"Package build failed: {exc}")
        raise SystemExit(1)
