# AL attempts
Disposition: in-progress
Next action: Complete the remaining official capture attempts and review routing evidence.

All access dates come from actual UTC capture timestamps. Candidate URLs were followed from the captured USA.gov state profile or the captured official state homepage.

## Conclusion

- INSUFFICIENT | CATEGORY_NOT_LOCATED
- Captures: captured=4; blocked=0; no-content=0; http-error=0; other error=0.
- Captured categories: business portal, charity.
- R11 is not satisfied. These records do not include sixteen attempts and two distinct candidate URLs in each required category. No category is declared not located.
- No jurisdiction pack, catalog rows, or registry status was changed in Phase 1.

| Category | Candidate URL | Discovered via | Result | Access date (UTC) | Page title | Capture ID |
|---|---|---|---|---|---|---|
| business portal | https://www.usa.gov/states/alabama | USA.gov state governments directory capture: `evidence/raw/connectivity/20261220T080637-06b74146.json` | captured / HTTP 200 | 12/20/2026 | Alabama \| USAGov Lock Warning | `evidence/raw/al/20261220T080837-eabdf3dd.json` |
| business portal | https://www.alabama.gov/ | USA.gov state profile capture: `evidence/raw/al/20261220T080837-eabdf3dd.json` | captured / HTTP 200 | 12/20/2026 | Alabama.gov \| The Official Website of the State of Alabama | `evidence/raw/al/20261220T081028-a1233150.json` |
| business portal | https://www.alabama.gov/ | USA.gov state profile capture: `evidence/raw/al/20261220T080837-eabdf3dd.json` | captured / HTTP 200 | 12/20/2026 | Alabama.gov \| The Official Website of the State of Alabama | `evidence/raw/al/20261220T081512-a1233150.json` |
| charity | https://www.alabamaag.gov/ | Official homepage capture: `evidence/raw/al/20261220T081028-a1233150.json` | captured / HTTP 200 | 12/20/2026 | Attorney General's Office - Alabama Attorney General's Office | `evidence/raw/al/20261220T082004-8a88f8bc.json` |

## attempt-report.py output

# AL attempts

Total captures: 4

| Category | Total | Captured | Blocked | HTTP error | No content | Other |
|---|---:|---:|---:|---:|---:|---:|
| business filing | 0 | 0 | 0 | 0 | 0 | 0 |
| tax | 0 | 0 | 0 | 0 | 0 | 0 |
| labor/UI/workers comp | 0 | 0 | 0 | 0 | 0 | 0 |
| industry regulator | 0 | 0 | 0 | 0 | 0 | 0 |
| charity | 1 | 1 | 0 | 0 | 0 | 0 |
| business portal | 3 | 3 | 0 | 0 | 0 | 0 |
| local | 0 | 0 | 0 | 0 | 0 | 0 |
| **Total** | 4 | 4 | 0 | 0 | 0 | 0 |
