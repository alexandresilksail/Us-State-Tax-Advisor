# U.S. State Tax Advisor Codex Skill

This is an installable Codex Skill. `SKILL.md` is the entry point; shared procedures and jurisdiction data live in `references/`. See `references/topic-catalog.md` for currently indexed jurisdiction packs and status counts.

## Install

Place the `us-state-tax-advisor` folder in a Codex skills directory such as `.agents/skills/` in a project or `~/.codex/skills/` for a personal installation. Keep the folder name aligned with the `name` in `SKILL.md`. Restart or refresh Codex if the skill list does not update.

## Extend to another jurisdiction

1. Follow `references/state-pack-template.md` and create only the requested `references/states/<id>/` pack and `references/catalogs/<id>.md` catalog; pack permissions follow `pack_status` in the state-pack template.
2. Define the jurisdiction's local-layer type, state-specific laws, and file variants in `profile.md`.
3. Inventory official services and verified commercial offerings before defining that jurisdiction's topic boundaries. Generate topic files from its actual laws and services; do not copy a fixed list from another jurisdiction.
4. Add catalog rows with authority, real reference paths, and a supported coverage state. Keep current values live-verified.
5. Run `python scripts/build-topic-index.py` to validate catalogs and rebuild the cross-jurisdiction index.

## Contents

- `references/topic-catalog.md`: generated jurisdiction links and coverage statistics.
- `references/catalogs/<id>.md`: jurisdiction topic inventories and coverage mappings.
- `references/states/<id>/`: state-specific packs discovered through the generated index.
- `references/state-pack-template.md`: profile-driven expansion process.
- `evals/states/<id>.md`: expected behaviors for each indexed jurisdiction and cross-jurisdiction handling.

This skill provides general information and is not a substitute for a licensed tax or legal professional.
