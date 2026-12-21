# NM attempts
Disposition: in-progress
Next action: Complete the remaining official capture attempts and review routing evidence.

All access dates come from actual UTC capture timestamps. Candidate URLs were followed from the captured USA.gov state profile or the captured official state homepage.

## Conclusion

- INSUFFICIENT | URL_NOT_FOUND
- Captures: captured=8; blocked=0; no-content=0; http-error=0; other error=0.
- Captured categories: business portal, tax, labor/UI/workers comp, industry regulator.
- R11 is not satisfied. These records do not include sixteen attempts and two distinct candidate URLs in each required category. No category is declared not located.
- No jurisdiction pack, catalog rows, or registry status was changed in Phase 1.

| Category | Candidate URL | Discovered via | Result | Access date (UTC) | Page title | Capture ID |
|---|---|---|---|---|---|---|
| business portal | https://www.usa.gov/states/new-mexico | USA.gov state governments directory capture: `evidence/raw/connectivity/20261220T080637-06b74146.json` | captured / HTTP 200 | 12/20/2026 | New Mexico \| USAGov Lock Warning | `evidence/raw/nm/20261220T080858-ae0f8172.json` |
| business portal | https://www.nm.gov/ | USA.gov state profile capture: `evidence/raw/nm/20261220T080858-ae0f8172.json` | captured / HTTP 200 | 12/20/2026 | Home - Official State of New Mexico Website | `evidence/raw/nm/20261220T081123-e9e597af.json` |
| business portal | https://www.nm.gov/ | USA.gov state profile capture: `evidence/raw/nm/20261220T080858-ae0f8172.json` | captured / HTTP 200 | 12/20/2026 | Home - Official State of New Mexico Website | `evidence/raw/nm/20261220T081558-e9e597af.json` |
| tax | https://tap.state.nm.us/tap/_ | Official homepage capture: `evidence/raw/nm/20261220T081123-e9e597af.json` | captured / HTTP 200 | 12/20/2026 | Taxpayer Access Point - State of New Mexico | `evidence/raw/nm/20261220T082431-e99bc718.json` |
| tax | https://www.tax.newmexico.gov/individuals/personal-income-tax-information-overview | Official homepage capture: `evidence/raw/nm/20261220T081123-e9e597af.json` | captured / HTTP 200 | 12/20/2026 | : Individuals Accessibility Tools Increase Text Decrease Text Grayscale Links Underline Readable Font Reset | `evidence/raw/nm/20261220T082446-9fd79f04.json` |
| labor/UI/workers comp | https://www.dws.state.nm.us/Unemployment | Official homepage capture: `evidence/raw/nm/20261220T081123-e9e597af.json` | captured / HTTP 200 | 12/20/2026 | New Mexico Department of Workforce Solutions > Unemployment | `evidence/raw/nm/20261220T082454-57333ff3.json` |
| industry regulator | https://wildlife.dgf.nm.gov/fishing/licenses-permits/ | Official homepage capture: `evidence/raw/nm/20261220T081123-e9e597af.json` | captured / HTTP 200 | 12/20/2026 | Licenses & Permits - NMDOW | `evidence/raw/nm/20261220T082506-c17b5bdf.json` |
| industry regulator | https://www.mvd.newmexico.gov/nm-drivers-licenses-ids/drivers-license/renew-a-driving-credential/ | Official homepage capture: `evidence/raw/nm/20261220T081123-e9e597af.json` | captured / HTTP 200 | 12/20/2026 | Renew a Driving Credential \| Motor Vehicle Division NM | `evidence/raw/nm/20261220T082510-2c61f13f.json` |

## attempt-report.py output

# NM attempts

Total captures: 8

| Category | Total | Captured | Blocked | HTTP error | No content | Other |
|---|---:|---:|---:|---:|---:|---:|
| business filing | 0 | 0 | 0 | 0 | 0 | 0 |
| tax | 2 | 2 | 0 | 0 | 0 | 0 |
| labor/UI/workers comp | 1 | 1 | 0 | 0 | 0 | 0 |
| industry regulator | 2 | 2 | 0 | 0 | 0 | 0 |
| charity | 0 | 0 | 0 | 0 | 0 | 0 |
| business portal | 3 | 3 | 0 | 0 | 0 | 0 |
| local | 0 | 0 | 0 | 0 | 0 | 0 |
| **Total** | 8 | 8 | 0 | 0 | 0 | 0 |
