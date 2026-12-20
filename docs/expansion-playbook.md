# Jurisdiction Expansion Playbook

This document governs routing expansion batches. It is development documentation and is excluded from runtime packages.

## Versioning

Increase `metadata.version` only when a jurisdiction changes pack status or runtime content changes. Development scripts, tests, and documentation changes alone do not change the version. A failed batch does not justify a version increase. If neither pack status nor runtime content changed, retain or restore the prior runtime version.

## R1

Create one commit per jurisdiction. Use `Add <ID> routing pack` or `Keep <ID> scaffold: <reason>`. Before each commit run `validate.py`, the complete test suite, `build-package.py`, and `check-package.py`, then record the results.

## R2

Use `scaffold-state.py` to create the directory. Record only pages actually opened. Use the actual access date. Do not copy dates or service descriptions between jurisdictions.

## R3

Open at least eight official pages covering business filing, tax, labor/UI/workers compensation, industry regulator, charity, business portal, and local services. If a category cannot be found, record the reason in `verification-notes.md`.

## R4

Record every visible first-level service item in `Services observed`, separated by semicolons. Use `single-service` for a page with one service.

## R5

Derive `local_layers` and `special_regimes` from opened pages. Every selected local layer needs `local_layers_evidence`. Leave unsupported values empty.

## R6

Add at least three jurisdiction-specific agency, tax, or fee terms from opened pages to `leak_terms`.

## R7

List only official domains from opened pages in `sources.md`. Explain any non-government domain as an exception.

## R8

Add at least five state-specific evaluation cases. Routing cases allow Intake and official entry points only. They do not analyze rules. Include an English-language case with a matching language notice.

## R9

If evidence, page access, or validation fails, return the jurisdiction to scaffold, delete its directory, and record the attempted pages and failure in the batch notes.

## R10

Candidate URLs must be discovered from official site navigation, an official sitemap, official search results, or links on an already captured page. Never guess URLs from memory. Record the discovery path for every candidate in the attempts log.

Use `docs/batch-notes/attempts-<batch>.md` with columns `Jurisdiction | Category | Candidate URL | Discovered via | Attempt result | Attempt date | Capture ID`. “Discovered via” names the official navigation page, sitemap, official search page, or parent capture that exposed the link. Record failed requests too.

## R11

Before marking any of the seven required categories not located, attempt at least two distinct candidate official URLs for that category. Record at least sixteen attempts for a jurisdiction before returning it to scaffold.

## R12

Record blocked URLs in `docs/batch-notes/needs-local-capture-<batch>.md` as tab-separated rows that `capture-evidence.py --batch` can read. Do not abandon a jurisdiction because one URL is blocked, and do not substitute an unrelated page for the requested category.

## R13

After the user submits locally captured files under `evidence/raw/`, run `ingest-captures.py` before continuing pack work. Keep at least two seconds between requests to a site, use no more than two concurrent requests, obey the applicable `robots.txt`, and stop when rate limited.

## R14

After completing each jurisdiction's capture pass, run `scripts/attempt-report.py --state <id>` and paste the unedited Markdown output into `docs/batch-notes/attempts/<id>.md` under a heading named `attempt-report.py output`. A `Keep <ID> scaffold: <reason>` commit is allowed only when the report and raw records show at least sixteen total captures and at least two captures in each of the seven required categories. The validator checks the pasted report against `evidence/raw/<id>/`.

## R15

When a page returns `no-content`, do not abandon that category. Try another official list page, service directory, or sitemap from the same agency, record the candidate URL, discovery path, result, and capture ID in the jurisdiction's attempts file, and explain the follow-up there. A no-content record cannot be used as verified evidence.

## R16

Each batch summary must report the total captures, counts for `captured`, `blocked`, `no-content`, and `http-error`, and the number of URLs that require local capture. Use the capture records and `needs-local-capture-<batch>.md` as the source for these counts.

## R17

If the user has submitted local capture results under `evidence/raw/`, run `ingest-captures.py` for every affected jurisdiction and re-evaluate its status before starting the next jurisdiction. Do not begin the next jurisdiction while those submitted captures remain un-ingested.
