# CT attempts
Disposition: in-progress
Next action: Complete the remaining official capture attempts and review routing evidence.

All access dates come from actual UTC capture timestamps. Candidate URLs were followed from the captured USA.gov state profile or the captured official state homepage.

## Conclusion

- INSUFFICIENT | CATEGORY_NOT_LOCATED
- Captures: captured=7; blocked=0; no-content=0; http-error=0; other error=0.
- Captured categories: business portal, tax, labor/UI/workers comp.
- R11 is not satisfied. These records do not include sixteen attempts and two distinct candidate URLs in each required category. No category is declared not located.
- No jurisdiction pack, catalog rows, or registry status was changed in Phase 1.

| Category | Candidate URL | Discovered via | Result | Access date (UTC) | Page title | Capture ID |
|---|---|---|---|---|---|---|
| business portal | https://www.usa.gov/states/connecticut | USA.gov state governments directory capture: `evidence/raw/connectivity/20261220T080637-06b74146.json` | captured / HTTP 200 | 12/20/2026 | Connecticut \| USAGov Lock Warning | `evidence/raw/ct/20261220T080842-6bfd26db.json` |
| business portal | https://portal.ct.gov/ | USA.gov state profile capture: `evidence/raw/ct/20261220T080842-6bfd26db.json` | captured / HTTP 200 | 12/20/2026 | CT.GOV-Connecticut's Official State Website | `evidence/raw/ct/20261220T081044-df7ca08a.json` |
| business portal | https://portal.ct.gov/ | USA.gov state profile capture: `evidence/raw/ct/20261220T080842-6bfd26db.json` | captured / HTTP 200 | 12/20/2026 | CT.GOV-Connecticut's Official State Website | `evidence/raw/ct/20261220T081523-9b7d7748.json` |
| tax | https://portal.ct.gov/drs/myconnect/myconnect | Official homepage capture: `evidence/raw/ct/20261220T081044-df7ca08a.json` | captured / HTTP 200 | 12/20/2026 | myconneCT | `evidence/raw/ct/20261220T082025-567c6e30.json` |
| tax | https://portal.ct.gov/services/revenue | Official homepage capture: `evidence/raw/ct/20261220T081044-df7ca08a.json` | captured / HTTP 200 | 12/20/2026 | CT.gov Revenue Topic | `evidence/raw/ct/20261220T082031-efb3136e.json` |
| labor/UI/workers comp | https://jobs.ct.gov/?language=en_US | Official homepage capture: `evidence/raw/ct/20261220T081044-df7ca08a.json` | captured / HTTP 200 | 12/20/2026 | Jobs.CT.Gov search | `evidence/raw/ct/20261220T082034-81ef36f6.json` |
| labor/UI/workers comp | https://portal.ct.gov/dol/communications/press-room/2026/ct-dept-of-labor-reemployct-cyberattack-update | Official homepage capture: `evidence/raw/ct/20261220T081044-df7ca08a.json` | captured / HTTP 200 | 12/20/2026 | CT Dept of Labor ReEmployCT Cyber attack Update search | `evidence/raw/ct/20261220T082042-74958cf5.json` |

## attempt-report.py output

# CT attempts

Total captures: 7

| Category | Total | Captured | Blocked | HTTP error | No content | Other |
|---|---:|---:|---:|---:|---:|---:|
| business filing | 0 | 0 | 0 | 0 | 0 | 0 |
| tax | 2 | 2 | 0 | 0 | 0 | 0 |
| labor/UI/workers comp | 2 | 2 | 0 | 0 | 0 | 0 |
| industry regulator | 0 | 0 | 0 | 0 | 0 | 0 |
| charity | 0 | 0 | 0 | 0 | 0 | 0 |
| business portal | 3 | 3 | 0 | 0 | 0 | 0 |
| local | 0 | 0 | 0 | 0 | 0 | 0 |
| **Total** | 7 | 7 | 0 | 0 | 0 | 0 |
