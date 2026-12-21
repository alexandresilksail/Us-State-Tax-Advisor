# LA attempts
Disposition: in-progress
Next action: Complete the remaining official capture attempts and review routing evidence.

All access dates come from actual UTC capture timestamps. Candidate URLs were followed from the captured USA.gov state profile or the captured official state homepage.

## Conclusion

- INSUFFICIENT | CATEGORY_NOT_LOCATED
- Captures: captured=4; blocked=0; no-content=0; http-error=0; other error=0.
- Captured categories: business portal, industry regulator.
- R11 is not satisfied. These records do not include sixteen attempts and two distinct candidate URLs in each required category. No category is declared not located.
- No jurisdiction pack, catalog rows, or registry status was changed in Phase 1.

| Category | Candidate URL | Discovered via | Result | Access date (UTC) | Page title | Capture ID |
|---|---|---|---|---|---|---|
| business portal | https://www.usa.gov/states/louisiana | USA.gov state governments directory capture: `evidence/raw/connectivity/20261220T080637-06b74146.json` | captured / HTTP 200 | 12/20/2026 | Louisiana \| USAGov Lock Warning | `evidence/raw/la/20261220T080840-57622978.json` |
| business portal | https://www.louisiana.gov/ | USA.gov state profile capture: `evidence/raw/la/20261220T080840-57622978.json` | captured / HTTP 200 | 12/20/2026 | Louisiana.gov - The official website of Louisiana | `evidence/raw/la/20261220T081040-63163b1b.json` |
| business portal | https://www.louisiana.gov/ | USA.gov state profile capture: `evidence/raw/la/20261220T080840-57622978.json` | captured / HTTP 200 | 12/20/2026 | Louisiana.gov - The official website of Louisiana | `evidence/raw/la/20261220T081519-63163b1b.json` |
| industry regulator | https://www.expresslane.org/ | Official homepage capture: `evidence/raw/la/20261220T081040-63163b1b.json` | captured / HTTP 200 | 12/20/2026 | Louisiana Office of Motor Vehicles | `evidence/raw/la/20261220T082007-8de35073.json` |

## attempt-report.py output

# LA attempts

Total captures: 4

| Category | Total | Captured | Blocked | HTTP error | No content | Other |
|---|---:|---:|---:|---:|---:|---:|
| business filing | 0 | 0 | 0 | 0 | 0 | 0 |
| tax | 0 | 0 | 0 | 0 | 0 | 0 |
| labor/UI/workers comp | 0 | 0 | 0 | 0 | 0 | 0 |
| industry regulator | 1 | 1 | 0 | 0 | 0 | 0 |
| charity | 0 | 0 | 0 | 0 | 0 | 0 |
| business portal | 3 | 3 | 0 | 0 | 0 | 0 |
| local | 0 | 0 | 0 | 0 | 0 | 0 |
| **Total** | 4 | 4 | 0 | 0 | 0 | 0 |
