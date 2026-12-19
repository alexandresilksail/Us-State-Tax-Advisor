from __future__ import annotations

import argparse
import re
import zipfile
from pathlib import Path

MAX_FILES = 300
MAX_BYTES = 10 * 1024 * 1024
SEMVER = re.compile(r"(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)(?:-[0-9A-Za-z.-]+)?(?:\+[0-9A-Za-z.-]+)?$")
TEXT_EXTENSIONS = {".md", ".yaml", ".yml", ".txt", ".json"}
PATH_REFERENCE = re.compile(r"(?<![A-Za-z0-9_])(?:references|states|scripts|evals)/[^\s)`\],;]+")

def parse_frontmatter(text):
    match = re.match(r"\A---\s*\n(.*?)\n---(?:\s|$)", text, re.S)
    if not match: raise ValueError("SKILL.md is missing frontmatter")
    values = {}; current = None
    for line in match.group(1).splitlines():
        if not line.strip(): continue
        if line.startswith("  ") and current == "metadata":
            key, sep, value = line.strip().partition(":")
            if not sep: raise ValueError("metadata value is not scalar")
            values.setdefault("metadata", {})[key] = value.strip().strip("'\""); continue
        key, sep, value = line.partition(":")
        if not sep: raise ValueError("invalid frontmatter line")
        key, value = key.strip(), value.strip()
        if key == "metadata": values[key] = {}; current = key
        else: values[key] = value.strip("'\""); current = key
    return values, text[match.end():]

def main(argv=None):
    parser = argparse.ArgumentParser(description="Validate a built skill ZIP.")
    parser.add_argument("zip", type=Path); args = parser.parse_args(argv); errors = []
    try:
        with zipfile.ZipFile(args.zip) as archive:
            infos = archive.infolist(); names = [info.filename for info in infos]
            if any("evidence/" in name.lower() or name.lower().startswith("evidence/") for name in names): errors.append("package must not contain evidence/ paths")
            if len(infos) > MAX_FILES: errors.append("file count exceeds 300")
            if sum(info.file_size for info in infos) > MAX_BYTES: errors.append("uncompressed size exceeds 10MB")
            if names.count("SKILL.md") != 1 or sum(Path(name).name == "SKILL.md" for name in names) != 1: errors.append("ZIP must contain exactly one root SKILL.md")
            if any(Path(name).suffix.lower() not in TEXT_EXTENSIONS for name in names if not name.endswith("/")): errors.append("binary or unsupported extension found")
            skill = archive.read("SKILL.md").decode("utf-8"); data, body = parse_frontmatter(skill)
            allowed = {"name", "description", "license", "compatibility", "metadata"}
            if set(data) - allowed: errors.append("frontmatter has disallowed top-level keys")
            name = data.get("name", "")
            if not 3 <= len(name) <= 64 or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name): errors.append("invalid skill name")
            if not 1 <= len(data.get("description", "")) <= 1024: errors.append("description must be 1-1024 characters")
            metadata = data.get("metadata", {}); required = {"version", "author", "display_name_zh", "display_name_en"}
            if set(metadata) != required: errors.append("metadata keys are incomplete")
            if not SEMVER.fullmatch(metadata.get("version", "")): errors.append("metadata.version is not SemVer")
            if len(body.splitlines()) > 500: errors.append("SKILL.md body exceeds 500 lines")
            if any(line.strip() == "---" for line in body.splitlines()): errors.append("SKILL.md body contains a standalone ---")
            for name in names:
                if Path(name).suffix.lower() in TEXT_EXTENSIONS:
                    text = archive.read(name).decode("utf-8")
                    if re.search(r"(?:^|[\\s(])evidence/", text, re.I): errors.append(f"package contains evidence/ path in {name}")
                    for target in re.findall(r"\]\(([^)\s]+)", text):
                        if target.startswith(("http://", "https://", "#")): continue
                        if target.endswith("/"): continue
                        clean = target.lstrip("./")
                        if clean and ("/" in clean or clean.endswith(".md")) and not any(candidate == clean or candidate.endswith("/" + clean) for candidate in names): errors.append(f"broken package reference in {name}: {target}")
                    for target in PATH_REFERENCE.findall(text):
                        clean = target.rstrip(".,;:)")
                        if "<" in clean or ">" in clean or "[" in clean or "]" in clean:
                            continue
                        if clean not in names and not any(candidate.endswith("/" + clean) for candidate in names): errors.append(f"broken package path in {name}: {clean}")
    except (OSError, zipfile.BadZipFile, UnicodeDecodeError, ValueError, KeyError) as exc: errors.append(str(exc))
    if errors:
        print("Package check failed:"); [print(f"- {error}") for error in errors]; return 1
    print("Package check passed."); return 0

if __name__ == "__main__": raise SystemExit(main())
