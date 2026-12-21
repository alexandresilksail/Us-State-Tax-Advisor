# MI attempts
Disposition: in-progress
Next action: Complete the remaining official capture attempts and review routing evidence.

On 2026-12-15, opened the Michigan Corporations page. HTML was returned, but the command output did not reliably capture its complete title and service list. One page also falls below the required inventory breadth. MI remains scaffold.

## Current capture attempt (UTC source timestamp)
| Jurisdiction | Category | Candidate URL | Discovered via | Attempt result | Attempt date | Capture ID |
|---|---|---|---|---|---|---|
| MI | business filing | https://www.michigan.gov/corporations | Historical batch-01/02 official entry record | blocked: robots.txt unavailable with HTTP 403 | 12/19/2026 15:20:24 | evidence/raw/mi/20261219T152024-52f9d78a.json |

## Current capture records

# MI attempts

Evidence records are listed from capture JSON. Blocked or incomplete pages are not verified inventory evidence.

Attempt records: 11; statuses: blocked=4, captured=7

| Category | Requested URL | Result | Captured UTC | Page title | Capture ID |
|---|---|---|---|---|---|
| business filing | https://www.michigan.gov/corporations | blocked (robots.txt could not be checked: URLError) | 2026-12-19T15:17:26Z |  | `evidence/raw/mi/20261219T151726-a2bb8c25.json` |
| business filing | https://www.michigan.gov/corporations | blocked (robots.txt unavailable with HTTP 403) | 2026-12-19T15:20:24Z |  | `evidence/raw/mi/20261219T152024-52f9d78a.json` |
| business filing | https://www.michigan.gov/corporations | captured (200) | 2026-12-20T02:02:14Z | Corporations Division | `evidence/raw/mi/20261220T020214-061f4e1b.json` |
| business filing | https://mibusinessregistry.lara.state.mi.us/ | blocked (403) | 2026-12-20T02:06:41Z |  | `evidence/raw/mi/20261220T020641-4f63297f.json` |
| business filing | https://mibusinessregistry.lara.state.mi.us/search/business | blocked (403) | 2026-12-20T02:06:44Z |  | `evidence/raw/mi/20261220T020644-b72b0768.json` |
| tax | https://www.michigan.gov/taxes/business-taxes/clearance | captured (200) | 2026-12-20T02:06:48Z | Tax Clearance | `evidence/raw/mi/20261220T020648-74066deb.json` |
| industry regulator | https://www.michigan.gov/cra | captured (200) | 2026-12-20T02:06:52Z | Cannabis Regulatory Agency | `evidence/raw/mi/20261220T020652-fb86155f.json` |
| industry regulator | https://www.michigan.gov/lara/learn-about/license-permits | captured (200) | 2026-12-20T02:06:56Z | Licensing & Permits | `evidence/raw/mi/20261220T020656-9e24c69a.json` |
| local | https://www.michigan.gov/lara/bureau-list/lcc/local-gov-law-enforce | captured (200) | 2026-12-20T02:07:00Z | Local Government & Law Enforcement Resources | `evidence/raw/mi/20261220T020700-46cee925.json` |
| business portal | https://www.michigan.gov/lara/bureau-list/cscl/corps/michigan-business-roadmap | captured (200) | 2026-12-20T02:07:04Z | Michigan Business Roadmap | `evidence/raw/mi/20261220T020704-3cab9471.json` |
| tax | https://www.michigan.gov/taxtrib/tribunal-information | captured (200) | 2026-12-20T02:07:09Z | About the Tribunal | `evidence/raw/mi/20261220T020709-1d95e90c.json` |

## attempt-report.py output

# MI attempts

Total captures: 11

| Category | Total | Captured | Blocked | HTTP error | No content | Other |
|---|---:|---:|---:|---:|---:|---:|
| business filing | 5 | 1 | 4 | 0 | 0 | 0 |
| tax | 2 | 2 | 0 | 0 | 0 | 0 |
| labor/UI/workers comp | 0 | 0 | 0 | 0 | 0 | 0 |
| industry regulator | 2 | 2 | 0 | 0 | 0 | 0 |
| charity | 0 | 0 | 0 | 0 | 0 | 0 |
| business portal | 1 | 1 | 0 | 0 | 0 | 0 |
| local | 1 | 1 | 0 | 0 | 0 | 0 |
| **Total** | 11 | 7 | 4 | 0 | 0 | 0 |
