# ME attempts
Disposition: in-progress
Next action: Complete the remaining official capture attempts and review routing evidence.

All access dates come from actual UTC capture timestamps. Candidate URLs were followed from the captured USA.gov state profile or the captured official state homepage.

## Conclusion

- INSUFFICIENT | PENDING_LOCAL_CAPTURE
- Captures: captured=4; blocked=1; no-content=0; http-error=0; other error=0.
- Captured categories: business portal, tax.
- R11 is not satisfied. These records do not include sixteen attempts and two distinct candidate URLs in each required category. No category is declared not located.
- No jurisdiction pack, catalog rows, or registry status was changed in Phase 1.

| Category | Candidate URL | Discovered via | Result | Access date (UTC) | Page title | Capture ID |
|---|---|---|---|---|---|---|
| business portal | https://www.usa.gov/states/maine | USA.gov state governments directory capture: `evidence/raw/connectivity/20261220T080637-06b74146.json` | captured / HTTP 200 | 12/20/2026 | Maine \| USAGov Lock Warning | `evidence/raw/me/20261220T080906-191ed3e9.json` |
| business portal | https://www.maine.gov/portal/index.html | USA.gov state profile capture: `evidence/raw/me/20261220T080906-191ed3e9.json` | captured / HTTP 200 | 12/20/2026 | Maine.gov | `evidence/raw/me/20261220T081231-825193c3.json` |
| business portal | https://www.maine.gov/portal/index.html | USA.gov state profile capture: `evidence/raw/me/20261220T080906-191ed3e9.json` | captured / HTTP 200 | 12/20/2026 | Maine.gov | `evidence/raw/me/20261220T081711-825193c3.json` |
| tax | https://apps1.web.maine.gov/online/bmv/rapid-renewal/ | Official homepage capture: `evidence/raw/me/20261220T081231-825193c3.json` | captured / HTTP 200 | 12/20/2026 | Rapid Renewal \| Vehicle & Trailer Registration Renewal Service | `evidence/raw/me/20261220T082916-6743be2d.json` |
| industry regulator | https://moses.informe.org/cgi-bin/online/moses_v3/index | Official homepage capture: `evidence/raw/me/20261220T081231-825193c3.json` | blocked / HTTP  | 12/20/2026 |  | `evidence/raw/me/20261220T082919-a4c085df.json` |

## attempt-report.py output

# ME attempts

Total captures: 5

| Category | Total | Captured | Blocked | HTTP error | No content | Other |
|---|---:|---:|---:|---:|---:|---:|
| business filing | 0 | 0 | 0 | 0 | 0 | 0 |
| tax | 1 | 1 | 0 | 0 | 0 | 0 |
| labor/UI/workers comp | 0 | 0 | 0 | 0 | 0 | 0 |
| industry regulator | 1 | 0 | 1 | 0 | 0 | 0 |
| charity | 0 | 0 | 0 | 0 | 0 | 0 |
| business portal | 3 | 3 | 0 | 0 | 0 | 0 |
| local | 0 | 0 | 0 | 0 | 0 | 0 |
| **Total** | 5 | 4 | 1 | 0 | 0 | 0 |
