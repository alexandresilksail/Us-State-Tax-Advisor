# NH attempts
Disposition: in-progress
Next action: Complete the remaining official capture attempts and review routing evidence.

All access dates come from actual UTC capture timestamps. Candidate URLs were followed from the captured USA.gov state profile or the captured official state homepage.

## Conclusion

- INSUFFICIENT | PENDING_LOCAL_CAPTURE
- Captures: captured=1; blocked=2; no-content=0; http-error=0; other error=0.
- Captured categories: business portal.
- R11 is not satisfied. These records do not include sixteen attempts and two distinct candidate URLs in each required category. No category is declared not located.
- No jurisdiction pack, catalog rows, or registry status was changed in Phase 1.

| Category | Candidate URL | Discovered via | Result | Access date (UTC) | Page title | Capture ID |
|---|---|---|---|---|---|---|
| business portal | https://www.usa.gov/states/new-hampshire | USA.gov state governments directory capture: `evidence/raw/connectivity/20261220T080637-06b74146.json` | captured / HTTP 200 | 12/20/2026 | New Hampshire \| USAGov Lock Warning | `evidence/raw/nh/20261220T080904-c5814b49.json` |
| business portal | https://www.nh.gov/index.htm | USA.gov state profile capture: `evidence/raw/nh/20261220T080904-c5814b49.json` | blocked / HTTP 403 | 12/20/2026 |  | `evidence/raw/nh/20261220T081228-6b993264.json` |
| business portal | https://www.nh.gov/index.htm | USA.gov state profile capture: `evidence/raw/nh/20261220T080904-c5814b49.json` | blocked / HTTP 403 | 12/20/2026 |  | `evidence/raw/nh/20261220T081709-36319f28.json` |

## attempt-report.py output

# NH attempts

Total captures: 3

| Category | Total | Captured | Blocked | HTTP error | No content | Other |
|---|---:|---:|---:|---:|---:|---:|
| business filing | 0 | 0 | 0 | 0 | 0 | 0 |
| tax | 0 | 0 | 0 | 0 | 0 | 0 |
| labor/UI/workers comp | 0 | 0 | 0 | 0 | 0 | 0 |
| industry regulator | 0 | 0 | 0 | 0 | 0 | 0 |
| charity | 0 | 0 | 0 | 0 | 0 | 0 |
| business portal | 3 | 1 | 2 | 0 | 0 | 0 |
| local | 0 | 0 | 0 | 0 | 0 | 0 |
| **Total** | 3 | 1 | 2 | 0 | 0 | 0 |
