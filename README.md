# U.S. State Tax Advisor Codex Skill

This is an installable Codex Skill. `SKILL.md` is the entry point; shared procedures and jurisdiction data live in `references/`. New York is the only populated jurisdiction. Other jurisdictions are intentionally not pre-populated. A jurisdiction can be served once its own pack passes the completion checklist; cross-jurisdiction comparison and routing wait until all related packs are complete.

## Install

Place the `us-state-tax-advisor` folder in a Codex skills directory such as `.agents/skills/` in a project or `~/.codex/skills/` for a personal installation. Keep the folder name aligned with the `name` in `SKILL.md`. Restart or refresh Codex if the skill list does not update.

## Extend to another jurisdiction

1. Follow `references/state-pack-template.md` and create only the requested `references/states/<id>/` pack and `references/catalogs/<id>.md` catalog.
2. Define the jurisdiction's local-layer type, state-specific laws, and file variants in `profile.md`.
3. Inventory official services and verified commercial offerings before defining that jurisdiction's topic boundaries. Generate topic files from its actual laws and services; do not copy a fixed list from NY.
4. Add catalog rows with authority, real reference paths, and a supported coverage state. Keep current values live-verified.
5. Run `python scripts/build-topic-index.py` to validate catalogs and rebuild the cross-jurisdiction index.

## Contents

- `references/topic-catalog.md`: generated jurisdiction links and coverage statistics.
- `references/catalogs/ny.md`: NY topic inventory and coverage mapping.
- `references/states/ny/`: the only populated jurisdiction pack.
- `references/state-pack-template.md`: profile-driven expansion process.
- `evals/ny-test-cases.md`: expected behaviors for NY and cross-jurisdiction handling.

This skill provides general information and is not a substitute for a licensed tax or legal professional.