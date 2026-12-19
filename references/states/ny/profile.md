---
jurisdiction: ny
jurisdiction_type: state
pack_status: research
evidence_schema_version: 1
evidence_provenance: legacy-manual
local_layers:
  - city-income-tax
  - local-sales-tax
  - local-business-tax
  - home-rule-admin
state_specific_laws:
  - New York LLC Transparency Act (LLCTA)
file_variants:
  local_layer: local-nyc.md
  intake_extra: intake-extra.md
special_regimes: []
local_layers_evidence:
  - layer: city-income-tax
    evidence_url: https://www.nyc.gov/site/finance/taxes/business-forms/business-forms.page
  - layer: local-sales-tax
    evidence_url: https://www.tax.ny.gov/bus/
  - layer: local-business-tax
    evidence_url: https://www.nyc.gov/site/finance/taxes/business-forms/business-forms.page
  - layer: home-rule-admin
    evidence_url: https://www.nyc.gov/site/dca/businesses/licenses.page
leak_terms:
  - MCTMT
  - PFL
  - DBL
  - Yonkers
  - New York City
  - LLCTA
  - NYC
topic_files: generated-from-jurisdiction-catalog
---

# New York Jurisdiction Profile

This profile selects New York-specific routing and file variants. It does not replace live legal research.

## Why this pack remains research

The commercial-service census is below the 20-independent-provider threshold in every listed category. The catalog still contains navigation-level and uncovered topics, and the official-service inventory is explicitly incomplete. Therefore the pack has not passed the template completion checklist.

- Catalog: `../../catalogs/ny.md`
- Pack directory: `.`
- Local layer: New York City and other applicable local tax material in `local-nyc.md`.
- State-specific law: LLCTA must remain distinct from federal FinCEN BOI reporting.
- Intake additions: `intake-extra.md` contains NY-specific residency and payroll facts.
