# IA attempts
Disposition: in-progress
Next action: Complete the remaining official capture attempts and review routing evidence.

All access dates come from actual UTC capture timestamps. Candidate URLs were followed from the captured USA.gov state profile or the captured official state homepage.

## Conclusion

- INSUFFICIENT | PENDING_LOCAL_CAPTURE
- Captures: captured=5; blocked=1; no-content=0; http-error=0; other error=0.
- Captured categories: business portal, industry regulator.
- R11 is not satisfied. These records do not include sixteen attempts and two distinct candidate URLs in each required category. No category is declared not located.
- No jurisdiction pack, catalog rows, or registry status was changed in Phase 1.

| Category | Candidate URL | Discovered via | Result | Access date (UTC) | Page title | Capture ID |
|---|---|---|---|---|---|---|
| business portal | https://www.usa.gov/states/iowa | USA.gov state governments directory capture: `evidence/raw/connectivity/20261220T080637-06b74146.json` | captured / HTTP 200 | 12/20/2026 | Iowa \| USAGov Lock Warning | `evidence/raw/ia/20261220T080850-f5fb92cf.json` |
| business portal | https://www.iowa.gov/ | USA.gov state profile capture: `evidence/raw/ia/20261220T080850-f5fb92cf.json` | captured / HTTP 200 | 12/20/2026 | Welcome \| Iowa.gov | `evidence/raw/ia/20261220T081104-b2f6139b.json` |
| business portal | https://www.iowa.gov/ | USA.gov state profile capture: `evidence/raw/ia/20261220T080850-f5fb92cf.json` | captured / HTTP 200 | 12/20/2026 | Welcome \| Iowa.gov | `evidence/raw/ia/20261220T081539-b2f6139b.json` |
| labor/UI/workers comp | https://www.iowaworks.gov/vosnet/default.aspx | Official homepage capture: `evidence/raw/ia/20261220T081104-b2f6139b.json` | blocked / HTTP 200 | 12/20/2026 |  | `evidence/raw/ia/20261220T082254-2f7b6f2e.json` |
| industry regulator | https://iowadot.gov/ | Official homepage capture: `evidence/raw/ia/20261220T081104-b2f6139b.json` | captured / HTTP 200 | 12/20/2026 | Welcome \| Department of Transportation | `evidence/raw/ia/20261220T082259-8906c265.json` |
| industry regulator | https://www.iowadnr.gov/ | Official homepage capture: `evidence/raw/ia/20261220T081104-b2f6139b.json` | captured / HTTP 200 | 12/20/2026 | Iowa Department of Natural Resources \| Department of Natural Resources | `evidence/raw/ia/20261220T082304-abeaa640.json` |

## attempt-report.py output

# IA attempts

Total captures: 6

| Category | Total | Captured | Blocked | HTTP error | No content | Other |
|---|---:|---:|---:|---:|---:|---:|
| business filing | 0 | 0 | 0 | 0 | 0 | 0 |
| tax | 0 | 0 | 0 | 0 | 0 | 0 |
| labor/UI/workers comp | 1 | 0 | 1 | 0 | 0 | 0 |
| industry regulator | 2 | 2 | 0 | 0 | 0 | 0 |
| charity | 0 | 0 | 0 | 0 | 0 | 0 |
| business portal | 3 | 3 | 0 | 0 | 0 | 0 |
| local | 0 | 0 | 0 | 0 | 0 | 0 |
| **Total** | 6 | 5 | 1 | 0 | 0 | 0 |
