# ID attempts
Disposition: in-progress
Next action: Complete the remaining official capture attempts and review routing evidence.

All access dates come from actual UTC capture timestamps. Candidate URLs were followed from the captured USA.gov state profile or the captured official state homepage.

## Conclusion

- INSUFFICIENT | URL_NOT_FOUND
- Captures: captured=7; blocked=0; no-content=0; http-error=0; other error=0.
- Captured categories: business portal, business filing, labor/UI/workers comp, industry regulator.
- R11 is not satisfied. These records do not include sixteen attempts and two distinct candidate URLs in each required category. No category is declared not located.
- No jurisdiction pack, catalog rows, or registry status was changed in Phase 1.

| Category | Candidate URL | Discovered via | Result | Access date (UTC) | Page title | Capture ID |
|---|---|---|---|---|---|---|
| business portal | https://www.usa.gov/states/idaho | USA.gov state governments directory capture: `evidence/raw/connectivity/20261220T080637-06b74146.json` | captured / HTTP 200 | 12/20/2026 | Idaho \| USAGov Lock Warning | `evidence/raw/id/20261220T080900-b7799989.json` |
| business portal | https://www.idaho.gov/ | USA.gov state profile capture: `evidence/raw/id/20261220T080900-b7799989.json` | captured / HTTP 200 | 12/20/2026 | Home \| Official Website for the State of Idaho | `evidence/raw/id/20261220T081126-d81c3182.json` |
| business portal | https://www.idaho.gov/ | USA.gov state profile capture: `evidence/raw/id/20261220T080900-b7799989.json` | captured / HTTP 200 | 12/20/2026 | Home \| Official Website for the State of Idaho | `evidence/raw/id/20261220T081601-d81c3182.json` |
| business filing | https://sos.idaho.gov/business-services-resources/ | Official homepage capture: `evidence/raw/id/20261220T081126-d81c3182.json` | captured / HTTP 200 | 12/20/2026 | Starting a Business – Idaho Secretary of State | `evidence/raw/id/20261220T082514-2a1cf558.json` |
| labor/UI/workers comp | https://lmi.idaho.gov/ | Official homepage capture: `evidence/raw/id/20261220T081126-d81c3182.json` | captured / HTTP 200 | 12/20/2026 | Welcome to Idaho Labor Market Information Home - Idaho Labor Market Information | `evidence/raw/id/20261220T082519-3f92f7f8.json` |
| industry regulator | https://dopl.idaho.gov/ | Official homepage capture: `evidence/raw/id/20261220T081126-d81c3182.json` | captured / HTTP 200 | 12/20/2026 | Welcome to Division of Occupational and Professional Licenses - Division of Occupational and Professional Licenses | `evidence/raw/id/20261220T082549-818ddef6.json` |
| industry regulator | https://itd.idaho.gov/itddmv/?target=Drivers-License-ID-Cards | Official homepage capture: `evidence/raw/id/20261220T081126-d81c3182.json` | captured / HTTP 200 | 12/20/2026 | Idaho Division of Motor Vehicles \| Idaho Transportation Department Idaho Transportation Department | `evidence/raw/id/20261220T082617-513ae813.json` |

## attempt-report.py output

# ID attempts

Total captures: 7

| Category | Total | Captured | Blocked | HTTP error | No content | Other |
|---|---:|---:|---:|---:|---:|---:|
| business filing | 1 | 1 | 0 | 0 | 0 | 0 |
| tax | 0 | 0 | 0 | 0 | 0 | 0 |
| labor/UI/workers comp | 1 | 1 | 0 | 0 | 0 | 0 |
| industry regulator | 2 | 2 | 0 | 0 | 0 | 0 |
| charity | 0 | 0 | 0 | 0 | 0 | 0 |
| business portal | 3 | 3 | 0 | 0 | 0 | 0 |
| local | 0 | 0 | 0 | 0 | 0 | 0 |
| **Total** | 7 | 7 | 0 | 0 | 0 | 0 |
