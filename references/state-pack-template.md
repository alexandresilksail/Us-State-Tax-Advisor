# State Pack Template and Completion Standard

Use only when explicitly asked to add a jurisdiction. Keep all jurisdiction-specific facts below `references/states/<id>/`; keep catalogs one file per jurisdiction. The generated `topic-catalog.md` is only an index.

## Pack status table — single source of truth

| pack_status | Required evidence | Allowed behavior |
|---|---|---|
| scaffold | Required structural skeleton only; no verified official inventory | Do not answer. State that the jurisdiction is not supported yet and record the request as pending. |
| routing | Official entry pages were actually opened and recorded with title, URL, access date and visible service scope | Intake is allowed and verified agency entry points may be given. Do not analyze rules or state substantive conclusions. |
| research | Topic research is underway; use only recorded and live-rechecked sources | Answer with all key conclusions capped at Medium confidence and state in the user's language (Chinese: “该州资料包未完成”; English: “This jurisdiction pack is incomplete.”). |
| complete | Every applicable completion item below passes | Answer normally, subject to live answer-time research and verification. Cross-jurisdiction comparisons require every involved pack to be complete. |

All runtime documents must refer to this table and must not restate status permissions.

## Required pack spine

Each pack contains `profile.md`, `overview.md`, `sources.md`, `inventory-log.md`, `commercial-services-inventory.md`, and `verification-notes.md`. Topic references and local-layer files are evidence-driven; do not create empty or copied chapters.

## Profile schema

```yaml
jurisdiction: xx
jurisdiction_type: state
pack_status: scaffold
evidence_schema_version: 2
local_layers: []
state_specific_laws: []
file_variants:
  local_layer: null
  intake_extra: null
special_regimes: []
leak_terms: []
```

For a scaffold only, `local_layers: []` means unresolved; routing or higher must declare at least one verified value. New packs use `evidence_schema_version: 2` and inventory rows include a `Capture ID` linked to a captured JSON file. New York retains schema 1 with `evidence_provenance: legacy-manual`; it cannot reach complete until its pages are recaptured under schema 2. Optional fields: `completion_attestation` (required for complete: `reviewer`, `review_date`, `evidence_commit`) and `leak_terms` (state-specific terms forbidden in shared documents). Required fields: `jurisdiction` (lowercase directory ID), `jurisdiction_type` (`state` or `district`), `pack_status`, `evidence_schema_version`, `local_layers` (list drawn from `city-income-tax`, `county-income-tax`, `local-sales-tax`, `local-business-tax`, `home-rule-admin`, `none`), `state_specific_laws`, `file_variants`, and `special_regimes`. The `special_regimes` list may include items such as `no-personal-income-tax`, `no-general-sales-tax`, and `monopolistic-workers-comp`; it may be empty. Every non-null file variant must exist inside the pack.

## Research and completion checklist

1. Inventory official business filing, tax, labor/insurance, industry-regulator, charity, business-portal and relevant local services. Log only pages actually opened, with real page title, URL, access date and visible service list.
2. Build the jurisdiction's official-domain whitelist from reviewed official sources. Separate federal sources and distinguish legal authority from filing systems.
3. Build the catalog from actual official inventories. Every row maps to an existing pack reference and has a specific lead authority and honest coverage grade.
4. Create only topic files justified by that jurisdiction's rules and service inventory. Each topic file has authorities, verified official deep links, forms only when opened and confirmed, search terms, Known pitfalls, and Recommended second-source type.
5. Commercial services use the shared schema in `commercial-services-inventory.md`. A category is major only after 20 independent provider records, each with a verified public service page and local availability. Deduplicate brands by parent company.
6. Verify year, effective dates, local overlays, exceptions, cross-jurisdiction isolation, and two-source support. Do not hard-code current values in research guidance.
7. Run the repository validators and test suite; regenerate the index only after validation succeeds.

A pack is `complete` only when all applicable official inventories and catalog topics are accounted for, commercial-service categories are accurately classified against the 20-provider evidence threshold, topic references meet their declared coverage, cross-jurisdiction isolation passes, and all machine-checkable validation succeeds. For each catalog-referenced topic file, the machine-checkable minimum is 600 characters, four H2/H3 headings, and three distinct official links on the whitelist. The profile must include a reviewer, ISO review date, and evidence commit. Do not infer completion from file count.

<!-- dev-only -->
## Scaffold command

`python scripts/scaffold-state.py --state <id>` creates only the required skeleton with `pack_status: scaffold`, “待核实” content and no URLs, providers or dates. It refuses an existing target. Research and catalog rows are added only after official inventory pages have actually been opened and logged.
<!-- /dev-only -->
