# MO attempts
Disposition: in-progress
Next action: Complete the remaining official capture attempts and review routing evidence.

All access dates come from actual UTC capture timestamps. Candidate URLs were followed from the captured USA.gov state profile or the captured official state homepage.

## Conclusion

- INSUFFICIENT | PENDING_LOCAL_CAPTURE
- Captures: captured=4; blocked=7; no-content=0; http-error=0; other error=0.
- Captured categories: business portal, business filing, charity.
- R11 is not satisfied. These records do not include sixteen attempts and two distinct candidate URLs in each required category. No category is declared not located.
- No jurisdiction pack, catalog rows, or registry status was changed in Phase 1.

| Category | Candidate URL | Discovered via | Result | Access date (UTC) | Page title | Capture ID |
|---|---|---|---|---|---|---|
| business portal | https://www.usa.gov/states/missouri | USA.gov state governments directory capture: `evidence/raw/connectivity/20261220T080637-06b74146.json` | captured / HTTP 200 | 12/20/2026 | Missouri \| USAGov Lock Warning | `evidence/raw/mo/20261220T080848-2ac13655.json` |
| business portal | https://www.mo.gov/ | USA.gov state profile capture: `evidence/raw/mo/20261220T080848-2ac13655.json` | blocked / HTTP 200 | 12/20/2026 |  | `evidence/raw/mo/20261220T081054-1663dba3.json` |
| business portal | https://www.mo.gov/ | USA.gov state profile capture: `evidence/raw/mo/20261220T080848-2ac13655.json` | captured / HTTP 200 | 12/20/2026 | Home \| MO.gov Lock | `evidence/raw/mo/20261220T081532-42a8c5f5.json` |
| business filing | https://my.mo.gov/gsp?id=all_services&categories=Business | Official homepage capture: `evidence/raw/mo/20261220T081532-42a8c5f5.json` | blocked / HTTP  | 12/20/2026 |  | `evidence/raw/mo/20261220T082053-7609aa4a.json` |
| business filing | https://sos.mo.gov | Official homepage capture: `evidence/raw/mo/20261220T081532-42a8c5f5.json` | captured / HTTP 200 | 12/20/2026 | Missouri Secretary of State | `evidence/raw/mo/20261220T082054-27d93416.json` |
| tax | https://mytax.mo.gov/rptp/portal/home/1099g-inquiry/!ut/p/z1/04_Sj9CPykssy0xPLMnMz0vMAfIjo8zijQwNjAw9nA38DcICTQwCgZRfsJeZgYGLuX44WIEBDuBooB9FjH48CqLwGx-uHwVWYmxh4OzuYWDk5R4abGTg6O8YahLm6AVkmUAV4DGjIDc0wiDTUREAzYWZHQ!!/dz/d5/L2dBISEvZ0FBIS9nQSEh/ | Official homepage capture: `evidence/raw/mo/20261220T081532-42a8c5f5.json` | blocked / HTTP  | 12/20/2026 |  | `evidence/raw/mo/20261220T082103-7c87a710.json` |
| labor/UI/workers comp | https://jobs.mo.gov | Official homepage capture: `evidence/raw/mo/20261220T081532-42a8c5f5.json` | blocked / HTTP 200 | 12/20/2026 |  | `evidence/raw/mo/20261220T082213-d0203228.json` |
| industry regulator | https://apps.mda.mo.gov/HayDirectory | Official homepage capture: `evidence/raw/mo/20261220T081532-42a8c5f5.json` | blocked / HTTP 200 | 12/20/2026 |  | `evidence/raw/mo/20261220T082222-d4062206.json` |
| industry regulator | https://sa.dor.mo.gov/mv/More/ | Official homepage capture: `evidence/raw/mo/20261220T081532-42a8c5f5.json` | blocked / HTTP 200 | 12/20/2026 |  | `evidence/raw/mo/20261220T082240-7224f28b.json` |
| charity | https://ago.mo.gov | Official homepage capture: `evidence/raw/mo/20261220T081532-42a8c5f5.json` | captured / HTTP 200 | 12/20/2026 | Attorney General Office of Missouri \| Jefferson City, Missouri | `evidence/raw/mo/20261220T082244-c0bd81fe.json` |
| local | https://mostateparks.com/basic-page/missouri-national-register-listings-0 | Official homepage capture: `evidence/raw/mo/20261220T081532-42a8c5f5.json` | blocked / HTTP 200 | 12/20/2026 |  | `evidence/raw/mo/20261220T082249-9ba23a53.json` |

## attempt-report.py output

# MO attempts

Total captures: 11

| Category | Total | Captured | Blocked | HTTP error | No content | Other |
|---|---:|---:|---:|---:|---:|---:|
| business filing | 2 | 1 | 1 | 0 | 0 | 0 |
| tax | 1 | 0 | 1 | 0 | 0 | 0 |
| labor/UI/workers comp | 1 | 0 | 1 | 0 | 0 | 0 |
| industry regulator | 2 | 0 | 2 | 0 | 0 | 0 |
| charity | 1 | 1 | 0 | 0 | 0 | 0 |
| business portal | 3 | 2 | 1 | 0 | 0 | 0 |
| local | 1 | 0 | 1 | 0 | 0 | 0 |
| **Total** | 11 | 4 | 7 | 0 | 0 | 0 |
