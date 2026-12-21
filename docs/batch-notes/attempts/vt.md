# VT attempts
Disposition: in-progress
Next action: Complete the remaining official capture attempts and review routing evidence.

All access dates come from actual UTC capture timestamps. Candidate URLs were followed from the captured USA.gov state profile or the captured official state homepage.

## Conclusion

- INSUFFICIENT | PENDING_LOCAL_CAPTURE
- Captures: captured=7; blocked=1; no-content=0; http-error=0; other error=0.
- Captured categories: business portal, business filing, tax, labor/UI/workers comp, industry regulator.
- R11 is not satisfied. These records do not include sixteen attempts and two distinct candidate URLs in each required category. No category is declared not located.
- No jurisdiction pack, catalog rows, or registry status was changed in Phase 1.

| Category | Candidate URL | Discovered via | Result | Access date (UTC) | Page title | Capture ID |
|---|---|---|---|---|---|---|
| business portal | https://www.usa.gov/states/vermont | USA.gov state governments directory capture: `evidence/raw/connectivity/20261220T080637-06b74146.json` | captured / HTTP 200 | 12/20/2026 | Vermont \| USAGov Lock Warning | `evidence/raw/vt/20261220T080908-692860d7.json` |
| business portal | https://www.vermont.gov/ | USA.gov state profile capture: `evidence/raw/vt/20261220T080908-692860d7.json` | captured / HTTP 200 | 12/20/2026 | Home \| Vermont.gov Lock | `evidence/raw/vt/20261220T081235-45177106.json` |
| business portal | https://www.vermont.gov/ | USA.gov state profile capture: `evidence/raw/vt/20261220T080908-692860d7.json` | captured / HTTP 200 | 12/20/2026 | Home \| Vermont.gov Lock | `evidence/raw/vt/20261220T081714-45177106.json` |
| business filing | https://sos.vermont.gov | Official homepage capture: `evidence/raw/vt/20261220T081235-45177106.json` | captured / HTTP 200 | 12/20/2026 | Home \| Secretary of State | `evidence/raw/vt/20261220T082920-7ad6b80f.json` |
| tax | https://myvtax.vermont.gov/ | Official homepage capture: `evidence/raw/vt/20261220T081235-45177106.json` | blocked / HTTP  | 12/20/2026 |  | `evidence/raw/vt/20261220T082926-b9631b73.json` |
| tax | https://tax.vermont.gov/business-and-corp/taxes-and-your-business | Official homepage capture: `evidence/raw/vt/20261220T081235-45177106.json` | captured / HTTP 200 | 12/20/2026 | Business Center \| Department of Taxes | `evidence/raw/vt/20261220T082957-0e712352.json` |
| labor/UI/workers comp | https://www.vermontjoblink.com/ada/r/ | Official homepage capture: `evidence/raw/vt/20261220T081235-45177106.json` | captured / HTTP 200 | 12/20/2026 | Vermont JobLink - Vermont JobLink | `evidence/raw/vt/20261220T083003-6da2e6c7.json` |
| industry regulator | https://permitnavigator.my.vermont.gov/s/ | Official homepage capture: `evidence/raw/vt/20261220T081235-45177106.json` | captured / HTTP 200 | 12/20/2026 | DEC Permit Navigator | `evidence/raw/vt/20261220T083008-567d59b1.json` |

## attempt-report.py output

# VT attempts

Total captures: 8

| Category | Total | Captured | Blocked | HTTP error | No content | Other |
|---|---:|---:|---:|---:|---:|---:|
| business filing | 1 | 1 | 0 | 0 | 0 | 0 |
| tax | 2 | 1 | 1 | 0 | 0 | 0 |
| labor/UI/workers comp | 1 | 1 | 0 | 0 | 0 | 0 |
| industry regulator | 1 | 1 | 0 | 0 | 0 | 0 |
| charity | 0 | 0 | 0 | 0 | 0 | 0 |
| business portal | 3 | 3 | 0 | 0 | 0 | 0 |
| local | 0 | 0 | 0 | 0 | 0 | 0 |
| **Total** | 8 | 7 | 1 | 0 | 0 | 0 |
