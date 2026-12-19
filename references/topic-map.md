# Jurisdiction Topic Catalog Schema

<!-- dev-only -->
Each requested jurisdiction gets one catalog at `references/catalogs/<jurisdiction>.md`. Topic boundaries and file mappings follow that jurisdiction's researched official service inventory and laws; they need not match another catalog row-for-row.

## Required table

Use exactly these columns so the repository index generator can validate the catalog:

| Category | Topic/service | Lead authority | Reference files | Coverage |
|---|---|---|---|---|
| [category] | [jurisdiction-specific topic] | [authority] | `states/xx/topic-file.md` | [专题级 / 导航级 / 未覆盖] |

A row can list multiple pack-relative files, each in backticks and separated by commas. Paths are relative to `references/`. Use only the three coverage values. Do not list a topic file that does not exist.

## Boundary rules

- The jurisdiction catalog is the topic-level source of truth.
- `references/topic-catalog.md` is only a generated jurisdiction index and statistics summary; do not add topic rows there.
- A catalog may contain topics absent from other jurisdictions and may omit topics not applicable there.
- Keep the shared workflow, intake method, source hierarchy, and verification protocol in shared references.
<!-- /dev-only -->
