# Jurisdiction routing upgrade status

Generated from capture JSON, the jurisdiction registry, and attempts logs by `scripts/status-report.py`.

## Overview

| Pack status | Jurisdictions |
|---|---:|
| routing | 0 |
| scaffold | 50 |

| Reason code | Jurisdictions |
|---|---:|
| BLOCKED_ANTIBOT | 7 |
| NETWORK_UNAVAILABLE | 19 |
| PENDING_LOCAL_CAPTURE | 26 |
| REDIRECT_FAILURE | 1 |
| ROBOTS_DISALLOWED | 3 |
| URL_NOT_FOUND | 2 |

| Batch | Captures | captured | blocked | no-content | http-error | error |
|---|---:|---:|---:|---:|---:|---:|
| batch-01 | 139 | 101 | 36 | 0 | 2 | 0 |
| batch-02 | 45 | 17 | 27 | 0 | 1 | 0 |
| batch-03 | 37 | 37 | 0 | 0 | 0 | 0 |
| batch-04 | 74 | 60 | 14 | 0 | 0 | 0 |
| batch-05 | 39 | 34 | 4 | 0 | 0 | 1 |

## Jurisdiction details

| Jurisdiction | Status | Attempted | Captures | captured / blocked / no-content | Categories | Reason codes | Next action |
|---|---|---|---:|---|---:|---|---|
| AK | scaffold | yes | 1 | 1 / 0 / 0 | 1/7 | — | Discover and capture official pages for: business filing, tax, labor/UI/workers comp, industry regulator, charity, local; record two distinct candidate URLs per category. |
| AL | scaffold | yes | 4 | 4 / 0 / 0 | 2/7 | — | Discover and capture official pages for: business filing, tax, labor/UI/workers comp, industry regulator, local; record two distinct candidate URLs per category. |
| AR | scaffold | yes | 3 | 1 / 2 / 0 | 1/7 | BLOCKED_ANTIBOT, PENDING_LOCAL_CAPTURE | Complete local capture from docs/batch-notes/needs-local-capture-batch-04.md, then ingest captures and review missing categories. |
| AZ | scaffold | yes | 3 | 0 / 3 / 0 | 0/7 | NETWORK_UNAVAILABLE, PENDING_LOCAL_CAPTURE | Complete local capture from docs/batch-notes/needs-local-capture-batch-02.md, then ingest captures and review missing categories. |
| CA | scaffold | yes | 12 | 1 / 11 / 0 | 1/7 | NETWORK_UNAVAILABLE, PENDING_LOCAL_CAPTURE | Complete local capture from docs/batch-notes/needs-local-capture-batch-01.md, then ingest captures and review missing categories. |
| CO | scaffold | yes | 3 | 0 / 3 / 0 | 0/7 | NETWORK_UNAVAILABLE, PENDING_LOCAL_CAPTURE | Complete local capture from docs/batch-notes/needs-local-capture-batch-02.md, then ingest captures and review missing categories. |
| CT | scaffold | yes | 7 | 7 / 0 / 0 | 3/7 | — | Discover and capture official pages for: business filing, industry regulator, charity, local; record two distinct candidate URLs per category. |
| DC | scaffold | yes | 1 | 1 / 0 / 0 | 1/7 | — | Discover and capture official pages for: business filing, tax, labor/UI/workers comp, industry regulator, charity, local; record two distinct candidate URLs per category. |
| DE | scaffold | yes | 37 | 31 / 6 / 0 | 5/7 | NETWORK_UNAVAILABLE, PENDING_LOCAL_CAPTURE | Complete local capture from docs/batch-notes/needs-local-capture-batch-01.md, then ingest captures and review missing categories. |
| FL | scaffold | yes | 39 | 29 / 8 / 0 | 6/7 | NETWORK_UNAVAILABLE, PENDING_LOCAL_CAPTURE, URL_NOT_FOUND | Complete local capture from docs/batch-notes/needs-local-capture-batch-01.md, then ingest captures and review missing categories. |
| GA | scaffold | yes | 3 | 0 / 3 / 0 | 0/7 | NETWORK_UNAVAILABLE, PENDING_LOCAL_CAPTURE | Complete local capture from docs/batch-notes/needs-local-capture-batch-02.md, then ingest captures and review missing categories. |
| HI | scaffold | yes | 2 | 2 / 0 / 0 | 1/7 | — | Discover and capture official pages for: business filing, tax, labor/UI/workers comp, industry regulator, charity, local; record two distinct candidate URLs per category. |
| IA | scaffold | yes | 6 | 5 / 1 / 0 | 2/7 | BLOCKED_ANTIBOT, PENDING_LOCAL_CAPTURE | Complete local capture from docs/batch-notes/needs-local-capture-batch-04.md, then ingest captures and review missing categories. |
| ID | scaffold | yes | 7 | 7 / 0 / 0 | 4/7 | — | Discover and capture official pages for: tax, charity, local; record two distinct candidate URLs per category. |
| IL | scaffold | yes | 2 | 0 / 2 / 0 | 0/7 | NETWORK_UNAVAILABLE, PENDING_LOCAL_CAPTURE | Complete local capture from docs/batch-notes/needs-local-capture-batch-01.md, then ingest captures and review missing categories. |
| IN | scaffold | yes | 4 | 4 / 0 / 0 | 2/7 | — | Discover and capture official pages for: business filing, tax, labor/UI/workers comp, charity, local; record two distinct candidate URLs per category. |
| KS | scaffold | yes | 13 | 11 / 2 / 0 | 6/7 | NETWORK_UNAVAILABLE, PENDING_LOCAL_CAPTURE | Complete local capture from docs/batch-notes/needs-local-capture-batch-04.md, then ingest captures and review missing categories. |
| KY | scaffold | yes | 3 | 3 / 0 / 0 | 1/7 | — | Discover and capture official pages for: business filing, tax, labor/UI/workers comp, industry regulator, charity, local; record two distinct candidate URLs per category. |
| LA | scaffold | yes | 4 | 4 / 0 / 0 | 2/7 | — | Discover and capture official pages for: business filing, tax, labor/UI/workers comp, charity, local; record two distinct candidate URLs per category. |
| MA | scaffold | yes | 2 | 2 / 0 / 0 | 1/7 | — | Discover and capture official pages for: tax, labor/UI/workers comp, industry regulator, charity, business portal, local; record two distinct candidate URLs per category. |
| MD | scaffold | yes | 6 | 5 / 1 / 0 | 3/7 | NETWORK_UNAVAILABLE, PENDING_LOCAL_CAPTURE | Complete local capture from docs/batch-notes/needs-local-capture-batch-02.md, then ingest captures and review missing categories. |
| ME | scaffold | yes | 5 | 4 / 1 / 0 | 2/7 | NETWORK_UNAVAILABLE, PENDING_LOCAL_CAPTURE | Complete local capture from docs/batch-notes/needs-local-capture-batch-05.md, then ingest captures and review missing categories. |
| MI | scaffold | yes | 11 | 7 / 4 / 0 | 5/7 | BLOCKED_ANTIBOT, NETWORK_UNAVAILABLE, PENDING_LOCAL_CAPTURE | Complete local capture from docs/batch-notes/needs-local-capture-batch-02.md, then ingest captures and review missing categories. |
| MN | scaffold | yes | 3 | 3 / 0 / 0 | 1/7 | — | Discover and capture official pages for: business filing, tax, labor/UI/workers comp, industry regulator, charity, local; record two distinct candidate URLs per category. |
| MO | scaffold | yes | 11 | 4 / 7 / 0 | 3/7 | BLOCKED_ANTIBOT, NETWORK_UNAVAILABLE, PENDING_LOCAL_CAPTURE, ROBOTS_DISALLOWED | Complete local capture from docs/batch-notes/needs-local-capture-batch-04.md, then ingest captures and review missing categories. |
| MS | scaffold | yes | 2 | 2 / 0 / 0 | 1/7 | — | Discover and capture official pages for: business filing, tax, labor/UI/workers comp, industry regulator, charity, local; record two distinct candidate URLs per category. |
| MT | scaffold | yes | 10 | 8 / 2 / 0 | 4/7 | BLOCKED_ANTIBOT, PENDING_LOCAL_CAPTURE | Complete local capture from docs/batch-notes/needs-local-capture-batch-04.md, then ingest captures and review missing categories. |
| NC | scaffold | yes | 3 | 0 / 3 / 0 | 0/7 | NETWORK_UNAVAILABLE, PENDING_LOCAL_CAPTURE | Complete local capture from docs/batch-notes/needs-local-capture-batch-02.md, then ingest captures and review missing categories. |
| ND | scaffold | yes | 2 | 2 / 0 / 0 | 1/7 | — | Discover and capture official pages for: business filing, tax, labor/UI/workers comp, industry regulator, charity, local; record two distinct candidate URLs per category. |
| NE | scaffold | yes | 10 | 10 / 0 / 0 | 7/7 | — | Complete provenance review and evaluate routing readiness. |
| NH | scaffold | yes | 3 | 1 / 2 / 0 | 1/7 | BLOCKED_ANTIBOT, PENDING_LOCAL_CAPTURE | Complete local capture from docs/batch-notes/needs-local-capture-batch-05.md, then ingest captures and review missing categories. |
| NJ | scaffold | yes | 2 | 0 / 2 / 0 | 0/7 | PENDING_LOCAL_CAPTURE | Complete local capture from docs/batch-notes/needs-local-capture-batch-01.md, then ingest captures and review missing categories. |
| NM | scaffold | yes | 8 | 8 / 0 / 0 | 4/7 | — | Discover and capture official pages for: business filing, charity, local; record two distinct candidate URLs per category. |
| NV | scaffold | yes | 2 | 0 / 2 / 0 | 0/7 | PENDING_LOCAL_CAPTURE, ROBOTS_DISALLOWED | Complete local capture from docs/batch-notes/needs-local-capture-batch-01.md, then ingest captures and review missing categories. |
| OH | scaffold | yes | 3 | 0 / 3 / 0 | 0/7 | NETWORK_UNAVAILABLE, PENDING_LOCAL_CAPTURE | Complete local capture from docs/batch-notes/needs-local-capture-batch-02.md, then ingest captures and review missing categories. |
| OK | scaffold | yes | 5 | 5 / 0 / 0 | 2/7 | — | Discover and capture official pages for: business filing, labor/UI/workers comp, industry regulator, charity, local; record two distinct candidate URLs per category. |
| OR | scaffold | yes | 3 | 3 / 0 / 0 | 1/7 | — | Discover and capture official pages for: business filing, tax, labor/UI/workers comp, industry regulator, charity, local; record two distinct candidate URLs per category. |
| PA | scaffold | yes | 3 | 0 / 2 / 0 | 0/7 | NETWORK_UNAVAILABLE, PENDING_LOCAL_CAPTURE, URL_NOT_FOUND | Complete local capture from docs/batch-notes/needs-local-capture-batch-02.md, then ingest captures and review missing categories. |
| RI | scaffold | yes | 12 | 11 / 0 / 0 | 5/7 | REDIRECT_FAILURE | Discover and capture official pages for: charity, local; record two distinct candidate URLs per category. |
| SC | scaffold | yes | 3 | 3 / 0 / 0 | 1/7 | — | Discover and capture official pages for: business filing, tax, labor/UI/workers comp, industry regulator, charity, local; record two distinct candidate URLs per category. |
| SD | scaffold | yes | 2 | 2 / 0 / 0 | 1/7 | — | Discover and capture official pages for: business filing, tax, labor/UI/workers comp, industry regulator, charity, local; record two distinct candidate URLs per category. |
| TN | scaffold | yes | 7 | 5 / 2 / 0 | 4/7 | NETWORK_UNAVAILABLE, PENDING_LOCAL_CAPTURE | Complete local capture from docs/batch-notes/needs-local-capture-batch-02.md, then ingest captures and review missing categories. |
| TX | scaffold | yes | 4 | 1 / 3 / 0 | 1/7 | NETWORK_UNAVAILABLE, PENDING_LOCAL_CAPTURE | Complete local capture from docs/batch-notes/needs-local-capture-batch-01.md, then ingest captures and review missing categories. |
| UT | scaffold | yes | 3 | 3 / 0 / 0 | 1/7 | — | Discover and capture official pages for: business filing, tax, labor/UI/workers comp, industry regulator, charity, local; record two distinct candidate URLs per category. |
| VA | scaffold | yes | 3 | 0 / 3 / 0 | 0/7 | NETWORK_UNAVAILABLE, PENDING_LOCAL_CAPTURE, ROBOTS_DISALLOWED | Complete local capture from docs/batch-notes/needs-local-capture-batch-02.md, then ingest captures and review missing categories. |
| VT | scaffold | yes | 8 | 7 / 1 / 0 | 5/7 | NETWORK_UNAVAILABLE, PENDING_LOCAL_CAPTURE | Complete local capture from docs/batch-notes/needs-local-capture-batch-05.md, then ingest captures and review missing categories. |
| WA | scaffold | yes | 2 | 0 / 2 / 0 | 0/7 | BLOCKED_ANTIBOT, PENDING_LOCAL_CAPTURE | Complete local capture from docs/batch-notes/needs-local-capture-batch-01.md, then ingest captures and review missing categories. |
| WI | scaffold | yes | 3 | 3 / 0 / 0 | 1/7 | — | Discover and capture official pages for: business filing, tax, labor/UI/workers comp, industry regulator, charity, local; record two distinct candidate URLs per category. |
| WV | scaffold | yes | 2 | 2 / 0 / 0 | 1/7 | — | Discover and capture official pages for: business filing, tax, labor/UI/workers comp, industry regulator, charity, local; record two distinct candidate URLs per category. |
| WY | scaffold | yes | 37 | 37 / 0 / 0 | 3/7 | — | Discover and capture official pages for: tax, labor/UI/workers comp, charity, local; record two distinct candidate URLs per category. |

## Root cause analysis

<!-- conclusion -->
- All 50 non-NY jurisdictions are `scaffold`; none is routing. Every one has capture or an attempts record. Across the five batches, there are 334 capture records: 249 captured, 81 blocked, 0 no-content, 3 HTTP errors, and 1 other error.
- `NETWORK_UNAVAILABLE` is the most frequent recorded cause code, affecting 19 jurisdictions. `PENDING_LOCAL_CAPTURE` affects 26, and `BLOCKED_ANTIBOT` affects 7. Cause-code totals overlap because one jurisdiction can have several causes.
- Six jurisdictions (AR, IA, MT, NH, NJ, WA) have only blocked-page retrieval causes recorded (`PENDING_LOCAL_CAPTURE`, with `BLOCKED_ANTIBOT` where a challenge signature was captured). This describes retrieval evidence only. Missing categories and the R11 attempt threshold still need review.
- `URL_NOT_FOUND` is recorded for 2 jurisdictions (FL and PA). No jurisdiction is labeled `CATEGORY_NOT_LOCATED`: the evidence does not show two distinct URLs in one category both returning HTTP 404. There are 0 no-content captures, so no current evidence supports a JS-rendering root cause.
- A category absent from captured evidence does not establish that the jurisdiction has no such service or authority. The current evidence also does not establish that any category is genuinely unavailable. Keep the seven-category requirement unchanged unless later official attempts support revising the template.
<!-- /conclusion -->

## Priority order

<!-- priority -->
1. **NE** — all 7 categories have captured pages, with 10 total attempts. Add at least 6 attempts and check that each category has two distinct candidate URLs before reassessing R11.
2. **FL** — 6/7 categories and 39 attempts. Complete local capture for blocked pages and find business-filing evidence.
3. **KS** — 6/7 categories and 13 attempts. Find charity evidence and add at least 3 attempts, then check the two-candidate-per-category rule.
4. **RI** — 5/7 categories and 12 attempts with no blocked pages. Find charity and local evidence and add at least 4 attempts, then check R11.
5. **DE** — 5/7 categories and 37 attempts. Resolve the blocked local-capture URLs and seek labor/UI/workers compensation and charity evidence.
6. **MI** — 5/7 categories and 11 attempts. Resolve blocked pages, find labor/UI/workers compensation and charity evidence, and add at least 5 attempts.

These are evidence-completion priorities, not declarations of routing readiness. For every jurisdiction, confirm the R11 minimum and two distinct candidate URLs in each required category before changing status.
<!-- /priority -->
