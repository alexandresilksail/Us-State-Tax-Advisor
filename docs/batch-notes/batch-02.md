# Batch 02 routing expansion report

This batch attempted scaffold-to-routing work for PA, OH, GA, NC, VA, MI, AZ, CO, MD, and TN. No jurisdiction met the routing gate, and no pack status changed. No rule analysis or commercial provider census was performed.

## Earlier failure types and this batch response

| Failure type | Earlier evidence | Response and outcome |
|---|---|---|
| Anti-bot, robots denial, or TLS failure | PA, OH, GA, NC, VA, MI, AZ, CO, TN | Retried recorded candidates. Most remained blocked. Michigan and Tennessee source pages later returned capture content. |
| Empty or incomplete page extraction | MI and MD records | Re-captured and ingested only captured JSON fields. |
| Limited category coverage | MD portal, MI filing page, TN SOS page | Followed only clearly recorded links in successful captures. Evidence remains short of category breadth. |
| Clock discrepancy | Newly captured records | Preserved UTC capture timestamps. They show 2026-12-20, later than the trusted client date 2026-12-15, so they are not treated as date-confirmed routing evidence. |
| Source discovery limitations | Seven jurisdictions lack successful navigation captures | Did not guess URLs. The R11 two-candidate-per-category and sixteen-attempt requirements are not met for those jurisdictions. |

## Results

| ID | Successful captures | Blocked | HTTP errors | Successful categories | Missing categories | Status |
|---|---:|---:|---:|---|---|---|
| PA | 0 | 2 | 1 | none | business filing, business portal, charity, industry regulator, labor/UI/workers comp, local, tax | scaffold |
| OH | 0 | 3 | 0 | none | business filing, business portal, charity, industry regulator, labor/UI/workers comp, local, tax | scaffold |
| GA | 0 | 3 | 0 | none | business filing, business portal, charity, industry regulator, labor/UI/workers comp, local, tax | scaffold |
| NC | 0 | 3 | 0 | none | business filing, business portal, charity, industry regulator, labor/UI/workers comp, local, tax | scaffold |
| VA | 0 | 3 | 0 | none | business filing, business portal, charity, industry regulator, labor/UI/workers comp, local, tax | scaffold |
| MI | 7 | 4 | 0 | business filing, business portal, industry regulator, local, tax | charity, labor/UI/workers comp | scaffold |
| AZ | 0 | 3 | 0 | none | business filing, business portal, charity, industry regulator, labor/UI/workers comp, local, tax | scaffold |
| CO | 0 | 3 | 0 | none | business filing, business portal, charity, industry regulator, labor/UI/workers comp, local, tax | scaffold |
| MD | 5 | 1 | 0 | business filing, business portal, tax | charity, industry regulator, labor/UI/workers comp, local | scaffold |
| TN | 5 | 2 | 0 | business filing, business portal, charity, tax | industry regulator, labor/UI/workers comp, local | scaffold |

## Remaining conditions

No jurisdiction entered routing. Successful captures for MI, TN, and MD are incomplete and carry a runtime clock discrepancy. The other jurisdictions have only blocked or insufficient records. The evidence log has not completed R11 minimum attempts for most jurisdictions, so this batch is recorded as incomplete rather than a successful routing batch.

## Blocked URL queue

See `needs-local-capture-batch-02.md`.

## Capture totals and local queue count

These totals are calculated from the capture records currently retained for this batch.

- Total captures: 45
- captured: 17
- blocked: 27
- no-content: 0
- http-error: 1
- URLs requiring local capture: 12
