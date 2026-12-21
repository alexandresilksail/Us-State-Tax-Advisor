# NE attempts
Disposition: in-progress
Next action: Complete the remaining official capture attempts and review routing evidence.

All access dates come from actual UTC capture timestamps. Candidate URLs were followed from the captured USA.gov state profile or the captured official state homepage.

## Conclusion

- INSUFFICIENT | URL_NOT_FOUND
- Captures: captured=10; blocked=0; no-content=0; http-error=0; other error=0.
- Captured categories: business portal, business filing, tax, labor/UI/workers comp, industry regulator, charity, local.
- R11 is not satisfied. These records do not include sixteen attempts and two distinct candidate URLs in each required category. No category is declared not located.
- No jurisdiction pack, catalog rows, or registry status was changed in Phase 1.

| Category | Candidate URL | Discovered via | Result | Access date (UTC) | Page title | Capture ID |
|---|---|---|---|---|---|---|
| business portal | https://www.usa.gov/states/nebraska | USA.gov state governments directory capture: `evidence/raw/connectivity/20261220T080637-06b74146.json` | captured / HTTP 200 | 12/20/2026 | Nebraska \| USAGov Lock Warning | `evidence/raw/ne/20261220T080856-ad90dfa2.json` |
| business portal | https://www.nebraska.gov/ | USA.gov state profile capture: `evidence/raw/ne/20261220T080856-ad90dfa2.json` | captured / HTTP 200 | 12/20/2026 | Home \| Nebraska.gov | `evidence/raw/ne/20261220T081118-8732b2c7.json` |
| business portal | https://www.nebraska.gov/ | USA.gov state profile capture: `evidence/raw/ne/20261220T080856-ad90dfa2.json` | captured / HTTP 200 | 12/20/2026 | Home \| Nebraska.gov | `evidence/raw/ne/20261220T081550-8732b2c7.json` |
| business filing | https://sos.nebraska.gov | Official homepage capture: `evidence/raw/ne/20261220T081118-8732b2c7.json` | captured / HTTP 200 | 12/20/2026 | Welcome \| Nebraska Secretary of State | `evidence/raw/ne/20261220T082403-85df295c.json` |
| tax | https://governor.nebraska.gov | Official homepage capture: `evidence/raw/ne/20261220T081118-8732b2c7.json` | captured / HTTP 200 | 12/20/2026 | Latest News \| Office of Governor Jim Pillen | `evidence/raw/ne/20261220T082407-4be66b64.json` |
| tax | https://revenue.nebraska.gov/about/frequently-asked-questions/nebraska-property-assessment-faqs | Official homepage capture: `evidence/raw/ne/20261220T081118-8732b2c7.json` | captured / HTTP 200 | 12/20/2026 | Nebraska Property Assessment FAQs \| Nebraska Department of Revenue | `evidence/raw/ne/20261220T082412-e0a1ea22.json` |
| labor/UI/workers comp | https://www.nebraska.gov/employment/find-job/ | Official homepage capture: `evidence/raw/ne/20261220T081118-8732b2c7.json` | captured / HTTP 200 | 12/20/2026 | Find a Job \| Nebraska.gov | `evidence/raw/ne/20261220T082416-d6f00ae8.json` |
| industry regulator | https://governor.nebraska.gov | Official homepage capture: `evidence/raw/ne/20261220T081118-8732b2c7.json` | captured / HTTP 200 | 12/20/2026 | Latest News \| Office of Governor Jim Pillen | `evidence/raw/ne/20261220T082420-4be66b64.json` |
| charity | https://ago.nebraska.gov | Official homepage capture: `evidence/raw/ne/20261220T081118-8732b2c7.json` | captured / HTTP 200 | 12/20/2026 | Welcome \| Nebraska Attorney General Mike Hilgers | `evidence/raw/ne/20261220T082421-5956451e.json` |
| local | https://revenue.nebraska.gov/about/frequently-asked-questions/nebraska-property-assessment-faqs | Official homepage capture: `evidence/raw/ne/20261220T081118-8732b2c7.json` | captured / HTTP 200 | 12/20/2026 | Nebraska Property Assessment FAQs \| Nebraska Department of Revenue | `evidence/raw/ne/20261220T082429-e0a1ea22.json` |

## attempt-report.py output

# NE attempts

Total captures: 10

| Category | Total | Captured | Blocked | HTTP error | No content | Other |
|---|---:|---:|---:|---:|---:|---:|
| business filing | 1 | 1 | 0 | 0 | 0 | 0 |
| tax | 2 | 2 | 0 | 0 | 0 | 0 |
| labor/UI/workers comp | 1 | 1 | 0 | 0 | 0 | 0 |
| industry regulator | 1 | 1 | 0 | 0 | 0 | 0 |
| charity | 1 | 1 | 0 | 0 | 0 | 0 |
| business portal | 3 | 3 | 0 | 0 | 0 | 0 |
| local | 1 | 1 | 0 | 0 | 0 | 0 |
| **Total** | 10 | 10 | 0 | 0 | 0 | 0 |
