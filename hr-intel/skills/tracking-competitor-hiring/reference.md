# Competitor job sources: endpoints, inputs and fields

## Free public boards (no key, no credits)

Board names are usually the company name in lowercase, sometimes with a suffix (`hubspotjobs`). A careers-page URL shows the real one.

| ATS | Endpoint | Notes |
|---|---|---|
| Greenhouse | `https://boards-api.greenhouse.io/v1/boards/<board>/departments` | Jobs grouped by department; small payload. Pay is not included. |
| Lever | `https://api.lever.co/v0/postings/<board>?mode=json` | `categories.team/department/location`, `workplaceType`, sometimes `salaryRange`. |
| Greenhouse EU | `https://boards-api.eu.greenhouse.io/v1/boards/<board>/departments` | For `job-boards.eu.greenhouse.io` boards. Same format. |
| Lever EU | `https://api.eu.lever.co/v0/postings/<board>?mode=json` | For `jobs.eu.lever.co` boards. Same format. |
| Ashby | `https://api.ashbyhq.com/posting-api/job-board/<board>?includeCompensation=true` | `department`, `location`, `isRemote`, posted pay in `compensation`. The payload is large (over 300 KB gzipped). Prefer the script. |

`scripts/ats_jobs.py` handles all three, normalizes them to `{id, title, department, location, remote, url, published, pay}`, and diffs snapshots.

## Paid: ATS feed (default fallback), `fantastic-jobs/career-site-job-listing-api`

Covers 275k+ career sites across 58 ATS platforms, including Workday and SuccessFactors.
Input (all currently open roles; `limit` must be 10 or more):
```json
{"organizationSearch": ["HubSpot"], "timeRange": "6m", "limit": 50, "descriptionType": "text"}
```
Fields:
```
title,organization,date_posted,locations_derived,ai_experience_level,ai_taxonomies_a,ai_work_arrangement,ai_salary_min_value,ai_salary_max_value,ai_salary_currency,ai_salary_unit_text,source,url
```
`ai_taxonomies_a` is a list of job families, and `ai_experience_level` is years (`0-2`, `2-5`, `5-10`, `10+`).

## Paid: LinkedIn jobs (cheap fallback), `valig/linkedin-jobs-scraper`

Input:
```json
{"companyName": ["HubSpot"], "location": "United States", "limit": 100}
```
Fields:
```
title,companyName,location,experienceLevel,contractType,postedDate,applicationsCount,salary,url
```
`applicationsCount` (for example "Over 200 applicants") shows demand. LinkedIn returns at most what its public search shows, so totals can be lower than the company's real count.

## Paid: company context, `harvestapi/linkedin-company`

Input: `{"companies": ["https://www.linkedin.com/company/hubspot"]}`
Fields: `name,employeeCount,followerCount,website,jobSearchUrl`

Open roles ÷ employees gives a rough hiring intensity. Compare it across competitors, not in absolute terms.
