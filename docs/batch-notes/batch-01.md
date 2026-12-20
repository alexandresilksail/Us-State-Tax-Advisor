# Batch 01 routing expansion report

This batch attempted only scaffold-to-routing work. No routing pack or topic file was created because no jurisdiction passed the evidence gate. No rule analysis, commercial provider census, tax rate, amount, threshold, deadline, or form number was added.

## Previous failure types and this batch response

| Jurisdiction | Earlier failure | Response in this batch |
|---|---|---|
| CA | Imperva/Akamai and robots failures on official filing and tax pages. | Retried recorded Secretary of State and tax candidates with the capture utility. One tax page was captured, but filing breadth and remaining categories are absent. |
| TX | Comptroller entry was blocked by Cloudflare. | Retried the recorded Comptroller page. One tax page was captured, with no other category evidence. |
| FL | Revenue entry was blocked or timed out; filing, labor, charity, and local coverage was incomplete. | Captured Revenue, Florida Commerce, and Attorney General pages from recorded official navigation candidates. Business filing remained blocked, so the pack stayed scaffold. |
| DE | Division of Corporations extraction and official directory access were incomplete. | Captured Corporation Division, tax, regulator, state directory, and local guide pages. Labor and charity pages were not captured, so the pack stayed scaffold. |
| NV | Secretary of State entry was anti-bot blocked. | Retried the recorded Nevada official portal candidate. Both records remained blocked. |
| WY | Business page extraction was unreliable and no verified official navigation URL had been preserved. | Captured the recorded Secretary of State business navigation and related pages. Only business filing, portal, and regulator categories succeeded. |
| WA | Corporations and Charities Filing System returned incomplete or blocked content. | Retried the recorded official filing candidate. Both records were blocked. |
| IL | Illinois business services page did not produce reliable extraction. | Retried the recorded official candidate. Both records were blocked. |
| MA | Corporations page was anti-bot blocked or empty. | Retried the recorded official candidate. Two responses had no reliable page title or service list. |
| NJ | The earlier business URL returned 404 and no verified alternative was available. | No new unrecorded URL was guessed. The recorded tax candidate remained blocked. |

## Results

| ID | Successful captures | Blocked | HTTP errors | Successful categories | Missing categories | Status |
|---|---:|---:|---:|---|---|---|
| CA | 1 | 11 | 0 | tax | business filing, business portal, charity, industry regulator, labor/UI/workers comp, local | scaffold |
| TX | 1 | 3 | 0 | tax | business filing, business portal, charity, industry regulator, labor/UI/workers comp, local | scaffold |
| FL | 29 | 8 | 2 | business portal, charity, industry regulator, labor/UI/workers comp, local, tax | business filing | scaffold |
| DE | 31 | 6 | 0 | business filing, business portal, industry regulator, local, tax | charity, labor/UI/workers comp | scaffold |
| NV | 0 | 2 | 0 | none | business filing, business portal, charity, industry regulator, labor/UI/workers comp, local, tax | scaffold |
| WY | 37 | 0 | 0 | business filing, business portal, industry regulator | charity, labor/UI/workers comp, local, tax | scaffold |
| WA | 0 | 2 | 0 | none | business filing, business portal, charity, industry regulator, labor/UI/workers comp, local, tax | scaffold |
| IL | 0 | 2 | 0 | none | business filing, business portal, charity, industry regulator, labor/UI/workers comp, local, tax | scaffold |
| MA | 2 | 0 | 0 | business filing | business portal, charity, industry regulator, labor/UI/workers comp, local, tax | scaffold |
| NJ | 0 | 2 | 0 | none | business filing, business portal, charity, industry regulator, labor/UI/workers comp, local, tax | scaffold |

## Evidence timing

The capture utility records timestamps from its UTC runtime clock. The newly created records are dated 2026-12-20 UTC. This differs from the client date context used for conversation display, so the records are retained with their original timestamps and should be re-captured locally before being treated as date-confirmed inventory evidence.

## Routing gate

No jurisdiction entered routing. The strongest partial result was FL, with 29 successful captures, but no successful business filing capture. DE had 31 successful captures but no labor/UI/workers compensation or charity capture. The other eight jurisdictions did not meet the successful-page and category requirements. No pack status or runtime version was changed.

## Local capture queue

See `needs-local-capture-batch-01.md` for blocked URLs in capture-batch format.

## Capture totals and local queue count

These totals are calculated from the capture records currently retained for this batch.

- Total captures: 139
- captured: 101
- blocked: 36
- no-content: 0
- http-error: 2
- URLs requiring local capture: 16
