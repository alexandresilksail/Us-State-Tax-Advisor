# KS attempts
Disposition: in-progress
Next action: Complete the remaining official capture attempts and review routing evidence.

All access dates come from actual UTC capture timestamps. Candidate URLs were followed from the captured USA.gov state profile or the captured official state homepage.

## Conclusion

- INSUFFICIENT | PENDING_LOCAL_CAPTURE
- Captures: captured=11; blocked=2; no-content=0; http-error=0; other error=0.
- Captured categories: business portal, business filing, tax, labor/UI/workers comp, industry regulator, local.
- R11 is not satisfied. These records do not include sixteen attempts and two distinct candidate URLs in each required category. No category is declared not located.
- No jurisdiction pack, catalog rows, or registry status was changed in Phase 1.

| Category | Candidate URL | Discovered via | Result | Access date (UTC) | Page title | Capture ID |
|---|---|---|---|---|---|---|
| business portal | https://www.usa.gov/states/kansas | USA.gov state governments directory capture: `evidence/raw/connectivity/20261220T080637-06b74146.json` | captured / HTTP 200 | 12/20/2026 | Kansas \| USAGov Lock Warning | `evidence/raw/ks/20261220T080852-fb533dee.json` |
| business portal | https://portal.kansas.gov/ | USA.gov state profile capture: `evidence/raw/ks/20261220T080852-fb533dee.json` | captured / HTTP 200 | 12/20/2026 | Home - Kansas.gov | `evidence/raw/ks/20261220T081107-fa303b3d.json` |
| business portal | https://portal.kansas.gov/ | USA.gov state profile capture: `evidence/raw/ks/20261220T080852-fb533dee.json` | captured / HTTP 200 | 12/20/2026 | Home - Kansas.gov | `evidence/raw/ks/20261220T081541-a7e57421.json` |
| business filing | https://sos.ks.gov/ | Official homepage capture: `evidence/raw/ks/20261220T081107-fa303b3d.json` | captured / HTTP 200 | 12/20/2026 | Kansas Secretary of State \| Home | `evidence/raw/ks/20261220T082310-96eb8268.json` |
| business filing | https://www.kansas.gov/businesscenter/ | Official homepage capture: `evidence/raw/ks/20261220T081107-fa303b3d.json` | captured / HTTP 200 | 12/20/2026 | Kansas Secretary of State \| Businesses \| Businesses Home | `evidence/raw/ks/20261220T082315-ff7615a9.json` |
| tax | https://portal.kansas.gov/services/taxes-finance/ | Official homepage capture: `evidence/raw/ks/20261220T081107-fa303b3d.json` | captured / HTTP 200 | 12/20/2026 | Taxes & Finance - Kansas.gov | `evidence/raw/ks/20261220T082329-325ccfc0.json` |
| tax | https://www.kansas.gov/propertytax/ | Official homepage capture: `evidence/raw/ks/20261220T081107-fa303b3d.json` | captured / HTTP 200 | 12/20/2026 | Kansas Property Tax Payment | `evidence/raw/ks/20261220T082331-a4892f8e.json` |
| labor/UI/workers comp | https://portal.kansas.gov/services/jobs-and-unemployment/ | Official homepage capture: `evidence/raw/ks/20261220T081107-fa303b3d.json` | captured / HTTP 200 | 12/20/2026 | Jobs & Unemployment - Kansas.gov | `evidence/raw/ks/20261220T082334-4bf0c21c.json` |
| industry regulator | https://license.gooutdoorskansas.com/Licensing/CustomerLookup.aspx | Official homepage capture: `evidence/raw/ks/20261220T081107-fa303b3d.json` | blocked / HTTP  | 12/20/2026 |  | `evidence/raw/ks/20261220T082335-c1d8329c.json` |
| industry regulator | https://www.ksrevenue.org/dovlicenses.html | Official homepage capture: `evidence/raw/ks/20261220T081107-fa303b3d.json` | captured / HTTP 200 | 12/20/2026 | Kansas Department of Revenue Division of Vehicles - Licensing and Identification Cards | `evidence/raw/ks/20261220T082340-9f79eb34.json` |
| charity | https://ag.ks.gov/home | Official homepage capture: `evidence/raw/ks/20261220T081107-fa303b3d.json` | blocked / HTTP  | 12/20/2026 |  | `evidence/raw/ks/20261220T082354-d0eb6b5a.json` |
| business portal | https://portal.kansas.gov/services/business-and-industry/ | USA.gov state profile capture: `evidence/raw/ks/20261220T080852-fb533dee.json` | captured / HTTP 200 | 12/20/2026 | Business & Industry - Kansas.gov | `evidence/raw/ks/20261220T082358-38a8cecc.json` |
| local | https://www.kansas.gov/propertytax/ | Official homepage capture: `evidence/raw/ks/20261220T081107-fa303b3d.json` | captured / HTTP 200 | 12/20/2026 | Kansas Property Tax Payment | `evidence/raw/ks/20261220T082401-a4892f8e.json` |

## attempt-report.py output

# KS attempts

Total captures: 13

| Category | Total | Captured | Blocked | HTTP error | No content | Other |
|---|---:|---:|---:|---:|---:|---:|
| business filing | 2 | 2 | 0 | 0 | 0 | 0 |
| tax | 2 | 2 | 0 | 0 | 0 | 0 |
| labor/UI/workers comp | 1 | 1 | 0 | 0 | 0 | 0 |
| industry regulator | 2 | 1 | 1 | 0 | 0 | 0 |
| charity | 1 | 0 | 1 | 0 | 0 | 0 |
| business portal | 4 | 4 | 0 | 0 | 0 | 0 |
| local | 1 | 1 | 0 | 0 | 0 | 0 |
| **Total** | 13 | 11 | 2 | 0 | 0 | 0 |
