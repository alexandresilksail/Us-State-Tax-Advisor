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

def compile_pack(sid, pack, out):
    core = {"profile.md", "overview.md", "sources.md"}
    evidence = {"inventory-log.md", "commercial-services-inventory.md", "verification-notes.md"}
    files = sorted(pack.glob("*.md"))
    topics = [path for path in files if path.name not in core | evidence]
    (out / f"{sid}.md").write_text("\n\n".join(rewrite(path.read_text(encoding="utf-8-sig"), sid) for path in files if path.name in core) + "\n", encoding="utf-8")
    (out / f"{sid}-topics.md").write_text("\n\n".join(f"# Topic: {path.stem}\n\n{rewrite(path.read_text(encoding='utf-8-sig'), sid)}" for path in topics) + "\n", encoding="utf-8")
    (out / f"{sid}-evidence.md").write_text("\n\n".join(rewrite((pack / name).read_text(encoding="utf-8-sig"), sid) for name in sorted(evidence) if (pack / name).is_file()) + "\n", encoding="utf-8")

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
        (staging / "SKILL.md").write_text(rewrite(skill), encoding="utf-8")
        runtime = staging / "references"; runtime.mkdir()
        names = ("intake-checklists.md", "answer-template.md", "source-policy.md", "verification-protocol.md", "style-guide.md", "topic-map.md", "state-pack-template.md", "jurisdictions.yaml", "topic-catalog.md")
        for name in names:
            source = refs / name
            if source.is_file(): (runtime / name).write_text(rewrite(source.read_text(encoding="utf-8-sig")), encoding="utf-8")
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
