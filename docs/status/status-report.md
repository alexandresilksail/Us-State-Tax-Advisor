# Jurisdiction routing upgrade status

Generated from capture JSON, the jurisdiction registry, and attempts logs by `scripts/status-report.py`.

## Overview

| Pack status | Jurisdictions |
|---|---:|
| routing | 0 |
| scaffold | 50 |

| Reason code | Jurisdictions |
|---|---:|
| BLOCKED_ANTIBOT | 13 |
| NETWORK_UNAVAILABLE | 7 |
| PENDING_LOCAL_CAPTURE | 19 |
| REDIRECT_FAILURE | 1 |
| ROBOTS_DISALLOWED | 3 |
| URL_NOT_FOUND | 2 |

| Batch | Captures | captured | blocked | no-content | http-error | error |
|---|---:|---:|---:|---:|---:|---:|
| batch-01 | 51 | 37 | 9 | 0 | 2 | 3 |
| batch-02 | 28 | 19 | 7 | 0 | 2 | 0 |
| batch-03 | 37 | 37 | 0 | 0 | 0 | 0 |
| batch-04 | 74 | 60 | 14 | 0 | 0 | 0 |
| batch-05 | 39 | 34 | 4 | 0 | 0 | 1 |

## Jurisdiction details

| Jurisdiction | Status | Attempted capture band | Raw active captures | captured / blocked / no-content | Relevant categories | Reason codes | Next action |
|---|---|---|---:|---|---:|---|---|
| AK | scaffold | 1–5 | 1 | 1 / 0 / 0 | 0/7 | — | Discover and capture official pages for: business filing, tax, labor/UI/workers comp, industry regulator, charity, local; record two distinct candidate URLs per category. |
| AL | scaffold | 1–5 | 4 | 4 / 0 / 0 | 1/7 | — | Discover and capture official pages for: business filing, tax, labor/UI/workers comp, industry regulator, local; record two distinct candidate URLs per category. |
| AR | scaffold | 1–5 | 3 | 1 / 2 / 0 | 0/7 | BLOCKED_ANTIBOT, PENDING_LOCAL_CAPTURE | Complete local capture from docs/batch-notes/needs-local-capture-batch-04.md, then ingest captures and review missing categories. |
| AZ | scaffold | 1–5 | 1 | 1 / 0 / 0 | 1/7 | — | Complete local capture from docs/batch-notes/needs-local-capture-batch-02.md, then ingest captures and review missing categories. |
| CA | scaffold | 1–5 | 3 | 2 / 1 / 0 | 1/7 | BLOCKED_ANTIBOT, PENDING_LOCAL_CAPTURE | Complete local capture from docs/batch-notes/needs-local-capture-batch-01.md, then ingest captures and review missing categories. |
| CO | scaffold | 1–5 | 1 | 1 / 0 / 0 | 1/7 | — | Complete local capture from docs/batch-notes/needs-local-capture-batch-02.md, then ingest captures and review missing categories. |
| CT | scaffold | 6–15 | 7 | 7 / 0 / 0 | 3/7 | — | Discover and capture official pages for: business filing, industry regulator, charity, local; record two distinct candidate URLs per category. |
| DC | scaffold | 1–5 | 1 | 1 / 0 / 0 | 0/7 | — | Discover and capture official pages for: business filing, tax, labor/UI/workers comp, industry regulator, charity, local; record two distinct candidate URLs per category. |
| DE | scaffold | 6–15 | 12 | 11 / 1 / 0 | 3/7 | NETWORK_UNAVAILABLE, PENDING_LOCAL_CAPTURE | Complete local capture from docs/batch-notes/needs-local-capture-batch-01.md, then ingest captures and review missing categories. |
| FL | scaffold | 6–15 | 15 | 13 / 0 / 0 | 5/7 | URL_NOT_FOUND | Complete local capture from docs/batch-notes/needs-local-capture-batch-01.md, then ingest captures and review missing categories. |
| GA | scaffold | 1–5 | 1 | 0 / 1 / 0 | 0/7 | BLOCKED_ANTIBOT, PENDING_LOCAL_CAPTURE | Complete local capture from docs/batch-notes/needs-local-capture-batch-02.md, then ingest captures and review missing categories. |
| HI | scaffold | 1–5 | 2 | 2 / 0 / 0 | 1/7 | — | Discover and capture official pages for: business filing, tax, labor/UI/workers comp, industry regulator, charity, local; record two distinct candidate URLs per category. |
| IA | scaffold | 6–15 | 6 | 5 / 1 / 0 | 1/7 | BLOCKED_ANTIBOT, PENDING_LOCAL_CAPTURE | Complete local capture from docs/batch-notes/needs-local-capture-batch-04.md, then ingest captures and review missing categories. |
| ID | scaffold | 6–15 | 7 | 7 / 0 / 0 | 4/7 | — | Discover and capture official pages for: tax, charity, local; record two distinct candidate URLs per category. |
| IL | scaffold | 1–5 | 1 | 0 / 1 / 0 | 0/7 | NETWORK_UNAVAILABLE, PENDING_LOCAL_CAPTURE | Complete local capture from docs/batch-notes/needs-local-capture-batch-01.md, then ingest captures and review missing categories. |
| IN | scaffold | 1–5 | 4 | 4 / 0 / 0 | 1/7 | — | Discover and capture official pages for: business filing, tax, labor/UI/workers comp, charity, local; record two distinct candidate URLs per category. |
| KS | scaffold | 6–15 | 13 | 11 / 2 / 0 | 5/7 | BLOCKED_ANTIBOT, NETWORK_UNAVAILABLE, PENDING_LOCAL_CAPTURE | Complete local capture from docs/batch-notes/needs-local-capture-batch-04.md, then ingest captures and review missing categories. |
| KY | scaffold | 1–5 | 3 | 3 / 0 / 0 | 1/7 | — | Discover and capture official pages for: business filing, tax, labor/UI/workers comp, industry regulator, charity, local; record two distinct candidate URLs per category. |
| LA | scaffold | 1–5 | 4 | 4 / 0 / 0 | 1/7 | — | Discover and capture official pages for: business filing, tax, labor/UI/workers comp, charity, local; record two distinct candidate URLs per category. |
| MA | scaffold | 1–5 | 1 | 0 / 1 / 0 | 0/7 | BLOCKED_ANTIBOT, PENDING_LOCAL_CAPTURE | Discover and capture official pages for: tax, labor/UI/workers comp, industry regulator, charity, business portal, local; record two distinct candidate URLs per category. |
| MD | scaffold | 1–5 | 5 | 5 / 0 / 0 | 3/7 | — | Complete local capture from docs/batch-notes/needs-local-capture-batch-02.md, then ingest captures and review missing categories. |
| ME | scaffold | 1–5 | 5 | 4 / 1 / 0 | 1/7 | NETWORK_UNAVAILABLE, PENDING_LOCAL_CAPTURE | Complete local capture from docs/batch-notes/needs-local-capture-batch-05.md, then ingest captures and review missing categories. |
| MI | scaffold | 6–15 | 9 | 7 / 2 / 0 | 5/7 | BLOCKED_ANTIBOT, PENDING_LOCAL_CAPTURE | Complete local capture from docs/batch-notes/needs-local-capture-batch-02.md, then ingest captures and review missing categories. |
| MN | scaffold | 1–5 | 3 | 3 / 0 / 0 | 0/7 | — | Discover and capture official pages for: business filing, tax, labor/UI/workers comp, industry regulator, charity, local; record two distinct candidate URLs per category. |
| MO | scaffold | 6–15 | 11 | 4 / 7 / 0 | 3/7 | BLOCKED_ANTIBOT, NETWORK_UNAVAILABLE, PENDING_LOCAL_CAPTURE, ROBOTS_DISALLOWED | Complete local capture from docs/batch-notes/needs-local-capture-batch-04.md, then ingest captures and review missing categories. |
| MS | scaffold | 1–5 | 2 | 2 / 0 / 0 | 1/7 | — | Discover and capture official pages for: business filing, tax, labor/UI/workers comp, industry regulator, charity, local; record two distinct candidate URLs per category. |
| MT | scaffold | 6–15 | 10 | 8 / 2 / 0 | 4/7 | BLOCKED_ANTIBOT, PENDING_LOCAL_CAPTURE | Complete local capture from docs/batch-notes/needs-local-capture-batch-04.md, then ingest captures and review missing categories. |
| NC | scaffold | 1–5 | 1 | 1 / 0 / 0 | 0/7 | — | Complete local capture from docs/batch-notes/needs-local-capture-batch-02.md, then ingest captures and review missing categories. |
| ND | scaffold | 1–5 | 2 | 2 / 0 / 0 | 1/7 | — | Discover and capture official pages for: business filing, tax, labor/UI/workers comp, industry regulator, charity, local; record two distinct candidate URLs per category. |
| NE | scaffold | 6–15 | 10 | 10 / 0 / 0 | 4/7 | — | Complete provenance review and evaluate routing readiness. |
| NH | scaffold | 1–5 | 3 | 1 / 2 / 0 | 0/7 | BLOCKED_ANTIBOT, PENDING_LOCAL_CAPTURE | Complete local capture from docs/batch-notes/needs-local-capture-batch-05.md, then ingest captures and review missing categories. |
| NJ | scaffold | 1–5 | 1 | 0 / 1 / 0 | 0/7 | BLOCKED_ANTIBOT, PENDING_LOCAL_CAPTURE | Complete local capture from docs/batch-notes/needs-local-capture-batch-01.md, then ingest captures and review missing categories. |
| NM | scaffold | 6–15 | 8 | 8 / 0 / 0 | 4/7 | — | Discover and capture official pages for: business filing, charity, local; record two distinct candidate URLs per category. |
| NV | scaffold | 1–5 | 2 | 0 / 2 / 0 | 0/7 | PENDING_LOCAL_CAPTURE, ROBOTS_DISALLOWED | Complete local capture from docs/batch-notes/needs-local-capture-batch-01.md, then ingest captures and review missing categories. |
| OH | scaffold | 1–5 | 1 | 0 / 1 / 0 | 0/7 | BLOCKED_ANTIBOT, PENDING_LOCAL_CAPTURE | Complete local capture from docs/batch-notes/needs-local-capture-batch-02.md, then ingest captures and review missing categories. |
| OK | scaffold | 1–5 | 5 | 5 / 0 / 0 | 2/7 | — | Discover and capture official pages for: business filing, labor/UI/workers comp, industry regulator, charity, local; record two distinct candidate URLs per category. |
| OR | scaffold | 1–5 | 3 | 3 / 0 / 0 | 0/7 | — | Discover and capture official pages for: business filing, tax, labor/UI/workers comp, industry regulator, charity, local; record two distinct candidate URLs per category. |
| PA | scaffold | 1–5 | 2 | 0 / 0 / 0 | 0/7 | URL_NOT_FOUND | Complete local capture from docs/batch-notes/needs-local-capture-batch-02.md, then ingest captures and review missing categories. |
| RI | scaffold | 6–15 | 12 | 11 / 0 / 0 | 4/7 | REDIRECT_FAILURE | Discover and capture official pages for: charity, local; record two distinct candidate URLs per category. |
| SC | scaffold | 1–5 | 3 | 3 / 0 / 0 | 1/7 | — | Discover and capture official pages for: business filing, tax, labor/UI/workers comp, industry regulator, charity, local; record two distinct candidate URLs per category. |
| SD | scaffold | 1–5 | 2 | 2 / 0 / 0 | 0/7 | — | Discover and capture official pages for: business filing, tax, labor/UI/workers comp, industry regulator, charity, local; record two distinct candidate URLs per category. |
| TN | scaffold | 1–5 | 4 | 4 / 0 / 0 | 3/7 | — | Complete local capture from docs/batch-notes/needs-local-capture-batch-02.md, then ingest captures and review missing categories. |
| TX | scaffold | 1–5 | 1 | 1 / 0 / 0 | 1/7 | — | Complete local capture from docs/batch-notes/needs-local-capture-batch-01.md, then ingest captures and review missing categories. |
| UT | scaffold | 1–5 | 3 | 3 / 0 / 0 | 0/7 | — | Discover and capture official pages for: business filing, tax, labor/UI/workers comp, industry regulator, charity, local; record two distinct candidate URLs per category. |
| VA | scaffold | 1–5 | 3 | 0 / 3 / 0 | 0/7 | PENDING_LOCAL_CAPTURE, ROBOTS_DISALLOWED | Complete local capture from docs/batch-notes/needs-local-capture-batch-02.md, then ingest captures and review missing categories. |
| VT | scaffold | 6–15 | 8 | 7 / 1 / 0 | 4/7 | NETWORK_UNAVAILABLE, PENDING_LOCAL_CAPTURE | Complete local capture from docs/batch-notes/needs-local-capture-batch-05.md, then ingest captures and review missing categories. |
| WA | scaffold | 1–5 | 2 | 0 / 2 / 0 | 0/7 | BLOCKED_ANTIBOT, PENDING_LOCAL_CAPTURE | Complete local capture from docs/batch-notes/needs-local-capture-batch-01.md, then ingest captures and review missing categories. |
| WI | scaffold | 1–5 | 3 | 3 / 0 / 0 | 1/7 | — | Discover and capture official pages for: business filing, tax, labor/UI/workers comp, industry regulator, charity, local; record two distinct candidate URLs per category. |
| WV | scaffold | 1–5 | 2 | 2 / 0 / 0 | 1/7 | — | Discover and capture official pages for: business filing, tax, labor/UI/workers comp, industry regulator, charity, local; record two distinct candidate URLs per category. |
| WY | scaffold | 6–15 | 13 | 10 / 0 / 0 | 2/7 | NETWORK_UNAVAILABLE | Discover and capture official pages for: tax, labor/UI/workers comp, charity, local; record two distinct candidate URLs per category. |

## Root cause analysis

<!-- conclusion -->
- All 50 non-NY jurisdictions are `scaffold`; none is routing. Every one has capture or an attempts record. After superseded records are excluded, the current report contains 229 active capture records: 187 captured, 34 blocked, 0 no-content, 4 HTTP errors, and 4 other errors.
- `PENDING_LOCAL_CAPTURE` affects 19 jurisdictions, `BLOCKED_ANTIBOT` affects 13, and `NETWORK_UNAVAILABLE` affects 7. Cause-code totals overlap because one jurisdiction can have several causes. These codes are derived only from the latest non-superseded records.
- The category relevance check reduced apparent coverage where a page title, h1, or content-area link did not contain a keyword for its assigned category. It also deduplicates URLs within a category and prevents one URL from counting in multiple categories.
- `URL_NOT_FOUND` is recorded for 2 jurisdictions (FL and PA). No jurisdiction is labeled `CATEGORY_NOT_LOCATED`: the evidence does not show two distinct URLs in one category both returning HTTP 404. There are 0 no-content captures, so no current evidence supports a JS-rendering root cause.
- A category absent from captured evidence does not establish that the jurisdiction has no such service or authority. The current evidence also does not establish that any category is genuinely unavailable. Keep the seven-category requirement unchanged unless later official attempts support revising the template.
<!-- /conclusion -->

## Priority order

<!-- priority -->
1. **NE** — 4/7 relevant categories and 10 active attempts. Add at least 6 attempts and obtain relevant pages for industry regulator, business portal, and local.
2. **FL** — 5/7 relevant categories and 15 active attempts. Add at least 1 attempt, obtain business-filing evidence, and resolve any blocked local-capture URLs.
3. **KS** — 5/7 relevant categories and 13 active attempts. Add at least 3 attempts and obtain relevant charity and local evidence.
4. **MI** — 5/7 relevant categories and 9 active attempts. Add at least 7 attempts and obtain relevant labor/UI/workers compensation and charity evidence.
5. **RI** — 4/7 relevant categories and 12 active attempts. Add at least 4 attempts and obtain business-filing, charity, and local evidence.
6. **VT** — 4/7 relevant categories and 8 active attempts. Add at least 8 attempts and obtain relevant labor/UI/workers compensation, charity, and local evidence.

These are evidence-completion priorities, not declarations of routing readiness. For every jurisdiction, confirm the R11 minimum and two distinct candidate URLs in each required category before changing status.
<!-- /priority -->
