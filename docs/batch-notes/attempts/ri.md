# RI attempts
Disposition: in-progress
Next action: Complete the remaining official capture attempts and review routing evidence.

All access dates come from actual UTC capture timestamps. Candidate URLs were followed from the captured USA.gov state profile or the captured official state homepage.

## Conclusion

- INSUFFICIENT | REDIRECT_FAILURE
- Captures: captured=11; blocked=0; no-content=0; http-error=0; other error=1.
- Captured categories: business portal, business filing, tax, labor/UI/workers comp, industry regulator.
- R11 is not satisfied. These records do not include sixteen attempts and two distinct candidate URLs in each required category. No category is declared not located.
- No jurisdiction pack, catalog rows, or registry status was changed in Phase 1.

| Category | Candidate URL | Discovered via | Result | Access date (UTC) | Page title | Capture ID |
|---|---|---|---|---|---|---|
| business portal | https://www.usa.gov/states/rhode-island | USA.gov state governments directory capture: `evidence/raw/connectivity/20261220T080637-06b74146.json` | captured / HTTP 200 | 12/20/2026 | Rhode Island \| USAGov Lock Warning | `evidence/raw/ri/20261220T080910-bfb5378b.json` |
| business portal | https://www.ri.gov/ | USA.gov state profile capture: `evidence/raw/ri/20261220T080910-bfb5378b.json` | captured / HTTP 200 | 12/20/2026 | RI.gov: Rhode Island Government | `evidence/raw/ri/20261220T081239-3b61fd26.json` |
| business portal | https://www.ri.gov/ | USA.gov state profile capture: `evidence/raw/ri/20261220T080910-bfb5378b.json` | captured / HTTP 200 | 12/20/2026 | RI.gov: Rhode Island Government | `evidence/raw/ri/20261220T081717-3b61fd26.json` |
| business filing | https://www.ri.gov/taxation/BAR/ | Official homepage capture: `evidence/raw/ri/20261220T081239-3b61fd26.json` | captured / HTTP 200 | 12/20/2026 | Business Registration | `evidence/raw/ri/20261220T083012-e47147b1.json` |
| business filing | https://www.sos.ri.gov/divisions/business-services/ri-business | Official homepage capture: `evidence/raw/ri/20261220T081239-3b61fd26.json` | captured / HTTP 200 | 12/20/2026 | RI Business - Rhode Island - Gregg M. Amore | `evidence/raw/ri/20261220T083015-91afa1a3.json` |
| tax | https://taxportal.ri.gov/ | Official homepage capture: `evidence/raw/ri/20261220T081239-3b61fd26.json` | captured / HTTP 200 | 12/20/2026 | Home | `evidence/raw/ri/20261220T083018-6f46bbbc.json` |
| tax | https://www.ri.gov/taxation/BAR/ | Official homepage capture: `evidence/raw/ri/20261220T081239-3b61fd26.json` | captured / HTTP 200 | 12/20/2026 | Business Registration | `evidence/raw/ri/20261220T083026-c338fbda.json` |
| labor/UI/workers comp | https://dlt.ri.gov/careertraining | Official homepage capture: `evidence/raw/ri/20261220T081239-3b61fd26.json` | error / HTTP  | 12/20/2026 |  | `evidence/raw/ri/20261220T083027-76ca39f4.json` |
| labor/UI/workers comp | https://dlt.ri.gov/ui | Official homepage capture: `evidence/raw/ri/20261220T081239-3b61fd26.json` | captured / HTTP 200 | 12/20/2026 | Unemployment Insurance \| RI Department of Labor & Training | `evidence/raw/ri/20261220T083040-62e83ca0.json` |
| industry regulator | https://www.ri.gov/DEM/commercialmarine/ | Official homepage capture: `evidence/raw/ri/20261220T081239-3b61fd26.json` | captured / HTTP 200 | 12/20/2026 | Commercial Marine License Information \| Rhode Island Department of Environmental Management | `evidence/raw/ri/20261220T083045-05b71376.json` |
| industry regulator | https://www.ri.gov/DEM/saltwater/ | Official homepage capture: `evidence/raw/ri/20261220T081239-3b61fd26.json` | captured / HTTP 200 | 12/20/2026 | RIO - Rhode Island Outdoors - Home | `evidence/raw/ri/20261220T083051-7d124fe0.json` |
| business portal | https://www.sos.ri.gov/divisions/business-services/ri-business | USA.gov state profile capture: `evidence/raw/ri/20261220T080910-bfb5378b.json` | captured / HTTP 200 | 12/20/2026 | RI Business - Rhode Island - Gregg M. Amore | `evidence/raw/ri/20261220T083101-91afa1a3.json` |

## attempt-report.py output

# RI attempts

Total captures: 12

| Category | Total | Captured | Blocked | HTTP error | No content | Other |
|---|---:|---:|---:|---:|---:|---:|
| business filing | 2 | 2 | 0 | 0 | 0 | 0 |
| tax | 2 | 2 | 0 | 0 | 0 | 0 |
| labor/UI/workers comp | 2 | 1 | 0 | 0 | 0 | 1 |
| industry regulator | 2 | 2 | 0 | 0 | 0 | 0 |
| charity | 0 | 0 | 0 | 0 | 0 | 0 |
| business portal | 4 | 4 | 0 | 0 | 0 | 0 |
| local | 0 | 0 | 0 | 0 | 0 | 0 |
| **Total** | 12 | 11 | 0 | 0 | 0 | 1 |
