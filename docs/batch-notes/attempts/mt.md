# MT attempts
Disposition: in-progress
Next action: Complete the remaining official capture attempts and review routing evidence.

All access dates come from actual UTC capture timestamps. Candidate URLs were followed from the captured USA.gov state profile or the captured official state homepage.

## Conclusion

- INSUFFICIENT | PENDING_LOCAL_CAPTURE
- Captures: captured=8; blocked=2; no-content=0; http-error=0; other error=0.
- Captured categories: business portal, tax, labor/UI/workers comp, charity.
- R11 is not satisfied. These records do not include sixteen attempts and two distinct candidate URLs in each required category. No category is declared not located.
- No jurisdiction pack, catalog rows, or registry status was changed in Phase 1.

| Category | Candidate URL | Discovered via | Result | Access date (UTC) | Page title | Capture ID |
|---|---|---|---|---|---|---|
| business portal | https://www.usa.gov/states/montana | USA.gov state governments directory capture: `evidence/raw/connectivity/20261220T080637-06b74146.json` | captured / HTTP 200 | 12/20/2026 | Montana \| USAGov Lock Warning | `evidence/raw/mt/20261220T080902-3c8be4ed.json` |
| business portal | https://mt.gov/ | USA.gov state profile capture: `evidence/raw/mt/20261220T080902-3c8be4ed.json` | captured / HTTP 200 | 12/20/2026 | MT.gov - Official State Website | `evidence/raw/mt/20261220T081223-d643370a.json` |
| business portal | https://mt.gov/ | USA.gov state profile capture: `evidence/raw/mt/20261220T080902-3c8be4ed.json` | captured / HTTP 200 | 12/20/2026 | MT.gov - Official State Website | `evidence/raw/mt/20261220T081705-c0a89437.json` |
| business filing | https://sosmt.gov/business/ | Official homepage capture: `evidence/raw/mt/20261220T081223-d643370a.json` | blocked / HTTP 403 | 12/20/2026 |  | `evidence/raw/mt/20261220T082652-f0d9a7ea.json` |
| tax | https://mtrevenue.gov/taxes/ | Official homepage capture: `evidence/raw/mt/20261220T081223-d643370a.json` | captured / HTTP 200 | 12/20/2026 | Business & Income Tax | `evidence/raw/mt/20261220T082655-b66d824f.json` |
| tax | https://revenue.mt.gov/taxes/#businessTaxes | Official homepage capture: `evidence/raw/mt/20261220T081223-d643370a.json` | captured / HTTP 200 | 12/20/2026 | Business & Income Tax | `evidence/raw/mt/20261220T082708-b66d824f.json` |
| labor/UI/workers comp | https://statecareers.mt.gov/ | Official homepage capture: `evidence/raw/mt/20261220T081223-d643370a.json` | captured / HTTP 200 | 12/20/2026 | State of Montana Careers \| Montana Department of Administration | `evidence/raw/mt/20261220T082710-7f3541ad.json` |
| labor/UI/workers comp | https://stats.bls.gov/eag/eag.mt.htm | Official homepage capture: `evidence/raw/mt/20261220T081223-d643370a.json` | blocked / HTTP 403 | 12/20/2026 |  | `evidence/raw/mt/20261220T082734-e9a08a2a.json` |
| charity | https://dojmt.gov/attorney-generals-office/attorney-general-opinions/ | Official homepage capture: `evidence/raw/mt/20261220T081223-d643370a.json` | captured / HTTP 200 | 12/20/2026 | Attorney General Opinions – Montana Department of Justice | `evidence/raw/mt/20261220T082738-f369cbd2.json` |
| business portal | https://business.mt.gov | USA.gov state profile capture: `evidence/raw/mt/20261220T080902-3c8be4ed.json` | captured / HTTP 200 | 12/20/2026 | Business \| Montana Department of Commerce | `evidence/raw/mt/20261220T082742-ca478850.json` |

## attempt-report.py output

# MT attempts

Total captures: 10

| Category | Total | Captured | Blocked | HTTP error | No content | Other |
|---|---:|---:|---:|---:|---:|---:|
| business filing | 1 | 0 | 1 | 0 | 0 | 0 |
| tax | 2 | 2 | 0 | 0 | 0 | 0 |
| labor/UI/workers comp | 2 | 1 | 1 | 0 | 0 | 0 |
| industry regulator | 0 | 0 | 0 | 0 | 0 | 0 |
| charity | 1 | 1 | 0 | 0 | 0 | 0 |
| business portal | 4 | 4 | 0 | 0 | 0 | 0 |
| local | 0 | 0 | 0 | 0 | 0 | 0 |
| **Total** | 10 | 8 | 2 | 0 | 0 | 0 |
