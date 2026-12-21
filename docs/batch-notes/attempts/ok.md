# OK attempts
Disposition: in-progress
Next action: Complete the remaining official capture attempts and review routing evidence.

All access dates come from actual UTC capture timestamps. Candidate URLs were followed from the captured USA.gov state profile or the captured official state homepage.

## Conclusion

- INSUFFICIENT | URL_NOT_FOUND
- Captures: captured=5; blocked=0; no-content=0; http-error=0; other error=0.
- Captured categories: business portal, tax.
- R11 is not satisfied. These records do not include sixteen attempts and two distinct candidate URLs in each required category. No category is declared not located.
- No jurisdiction pack, catalog rows, or registry status was changed in Phase 1.

| Category | Candidate URL | Discovered via | Result | Access date (UTC) | Page title | Capture ID |
|---|---|---|---|---|---|---|
| business portal | https://www.usa.gov/states/oklahoma | USA.gov state governments directory capture: `evidence/raw/connectivity/20261220T080637-06b74146.json` | captured / HTTP 200 | 12/20/2026 | Oklahoma \| USAGov Lock Warning | `evidence/raw/ok/20261220T080846-c3566d6d.json` |
| business portal | https://oklahoma.gov/ | USA.gov state profile capture: `evidence/raw/ok/20261220T080846-c3566d6d.json` | captured / HTTP 200 | 12/20/2026 | Oklahoma.gov Home | `evidence/raw/ok/20261220T081051-9beea3ef.json` |
| business portal | https://oklahoma.gov/ | USA.gov state profile capture: `evidence/raw/ok/20261220T080846-c3566d6d.json` | captured / HTTP 200 | 12/20/2026 | Oklahoma.gov Home | `evidence/raw/ok/20261220T081529-9beea3ef.json` |
| tax | https://oklahoma.gov/tax | Official homepage capture: `evidence/raw/ok/20261220T081051-9beea3ef.json` | captured / HTTP 200 | 12/20/2026 | Oklahoma Tax Commission | `evidence/raw/ok/20261220T082045-b10808ff.json` |
| business portal | https://www.okcommerce.gov | USA.gov state profile capture: `evidence/raw/ok/20261220T080846-c3566d6d.json` | captured / HTTP 200 | 12/20/2026 | Oklahoma Department of Commerce \| Building business in OK | `evidence/raw/ok/20261220T082050-929a790e.json` |

## attempt-report.py output

# OK attempts

Total captures: 5

| Category | Total | Captured | Blocked | HTTP error | No content | Other |
|---|---:|---:|---:|---:|---:|---:|
| business filing | 0 | 0 | 0 | 0 | 0 | 0 |
| tax | 1 | 1 | 0 | 0 | 0 | 0 |
| labor/UI/workers comp | 0 | 0 | 0 | 0 | 0 | 0 |
| industry regulator | 0 | 0 | 0 | 0 | 0 | 0 |
| charity | 0 | 0 | 0 | 0 | 0 | 0 |
| business portal | 4 | 4 | 0 | 0 | 0 | 0 |
| local | 0 | 0 | 0 | 0 | 0 | 0 |
| **Total** | 5 | 5 | 0 | 0 | 0 | 0 |
