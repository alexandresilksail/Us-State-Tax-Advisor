# State Pack Template and Completion Standard

Use only when explicitly asked to add a jurisdiction. Never create unrequested jurisdiction content. The directory layout is consistent; topic-file count and boundaries are evidence-driven and may differ by jurisdiction.

## Required pack spine

Every populated jurisdiction has these files under `references/states/<jurisdiction>/`:

- `profile.md`: jurisdiction ID, local-layer type, state-specific laws, and configured file variants.
- `overview.md`: agencies and high-level tax/business-service routing.
- `sources.md`: official-domain whitelist and agency entry points.
- `inventory-log.md`: official service pages actually opened, with URLs, titles, access dates, and listed services.
- `commercial-services-inventory.md`: candidate market categories and provider evidence, including below-threshold categories.
- `verification-notes.md`: jurisdiction-specific pitfalls and recommended second-source types.

Create topic references only for topics present in that jurisdiction's researched catalog. Do not create empty or copied chapters to match another jurisdiction. Create a local-layer file only when `profile.md` declares one in `file_variants`.

## Profile schema

Use YAML frontmatter with these fields:

```yaml
jurisdiction: XX
local_layer_type: city-income-tax
state_specific_laws: []
file_variants:
  local_layer: null
```

`local_layer_type` describes the jurisdiction's local tax structure; allowed values are `city-income-tax`, `local-surcharge-only`, and `none`. It is not a taxpayer-specific legal conclusion. List state-specific laws by official short name and research them in relevant topic references. `file_variants.local_layer` is null when no dedicated local-layer file is needed.

## Research sequence

1. Inventory official business filing services; tax business and individual services; labor/UI/workers' compensation; industry regulators; charities; business portals; and relevant local government services. Record only pages actually opened in `inventory-log.md`.
2. Compare public offerings from independent service providers. A service category qualifies as major only after at least 20 independent providers publicly list it. Count a provider once per category per jurisdiction only when evidence shows it offers the service in that jurisdiction; a national provider may count once locally when public materials establish local availability. Deduplicate commonly controlled brands and record provider, page title, URL, access date, and evidence. Do not infer profitability; retain below-threshold categories without calling them major.
3. Build the official-domain whitelist, separating state, local, and federal sources.
4. Build `references/catalogs/<jurisdiction>.md` with columns: category, topic/service, lead authority, pack-relative reference files, and coverage. Map rows to actual files in the pack.
5. Create topic references based on that jurisdiction's actual laws, agency services, and inventory. Each topic reference includes known pitfalls and recommended second-source type. Confirm official forms before listing them.
6. Check source dates, effective years, two-source support, conflicts, local overlays, and cross-jurisdiction isolation. Do not hard-code current rates, thresholds, deadlines, or unverified form numbers.
7. Update intake/evaluations only where jurisdiction-specific facts require it. Keep shared workflow and generic evaluation behavior in shared references.
8. Run `python scripts/build-topic-index.py` to validate catalogs and refresh the generated index.

## Completion checklist

- [ ] Required pack files are present and profile fields are valid.
- [ ] Official inventories cover business filings, tax, labor/insurance, industry, charities, portals, and relevant local services; evidence reflects pages actually opened.
- [ ] Each asserted major commercial service category has 20 individually evidenced independent providers in that jurisdiction; national providers count only with local-availability evidence.
- [ ] Catalog rows point to real pack files and use a valid coverage label.
- [ ] Topic chapters reflect this jurisdiction; no empty placeholders or copied foreign rules.
- [ ] Topic files include known pitfalls and recommended second-source types.
- [ ] Current numbers and forms are verified live; no static current rate, threshold, or deadline is asserted.
- [ ] Unsupported topics stay guidance-only; no cross-jurisdiction rule leakage.
- [ ] Index generation succeeds and reports topic counts by coverage state.
- [ ] Set `pack_status: complete` only after every applicable item in this checklist passes; otherwise retain `research`.
- [ ] This jurisdiction may be served once its own pack is complete. Cross-jurisdiction comparison and routing remain deferred until all related jurisdiction packs are complete.