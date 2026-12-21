# IN attempts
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
| business portal | https://www.usa.gov/states/indiana | USA.gov state governments directory capture: `evidence/raw/connectivity/20261220T080637-06b74146.json` | captured / HTTP 200 | 12/20/2026 | Indiana \| USAGov Lock Warning | `evidence/raw/in/20261220T080821-40445588.json` |
| business portal | https://www.in.gov/core/index.html | USA.gov state profile capture: `evidence/raw/in/20261220T080821-40445588.json` | captured / HTTP 200 | 12/20/2026 | IN.gov \| The Official Website of the State of Indiana | `evidence/raw/in/20261220T081016-c10489ff.json` |
| business portal | https://www.in.gov/core/index.html | USA.gov state profile capture: `evidence/raw/in/20261220T080821-40445588.json` | captured / HTTP 200 | 12/20/2026 | IN.gov \| The Official Website of the State of Indiana | `evidence/raw/in/20261220T081502-c10489ff.json` |
| industry regulator | https://www.in.gov/pla/license/ | Official homepage capture: `evidence/raw/in/20261220T081016-c10489ff.json` | captured / HTTP 200 | 12/20/2026 | PLA Online Services: PLA Online Services IN.gov | `evidence/raw/in/20261220T082000-470d2edc.json` |

## attempt-report.py output

# IN attempts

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
