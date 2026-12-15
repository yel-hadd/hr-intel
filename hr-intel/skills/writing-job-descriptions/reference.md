# JD market sources, language and pay-transparency checks

## Contents
- Market sources (inputs and fields)
- Inclusive-language replacements
- Pay-transparency jurisdictions

## Market sources

**ATS feed (default): `fantastic-jobs/career-site-job-listing-api`**
```json
{"titleSearch": ["Product Designer"], "locationSearch": ["United States"], "timeRange": "6m", "limit": 20,
 "aiExperienceLevelFilter": ["2-5"], "descriptionType": "text"}
```
`locationSearch` takes full English names: `"Austin, Texas, United States"`, `"London, England, United Kingdom"`, or a country. `aiExperienceLevelFilter` takes `0-2`, `2-5`, `5-10` or `10+`; leave it out if unsure. `limit` must be 10 or more.
Fields:
```
title,organization,locations_derived,ai_experience_level,ai_key_skills,ai_requirements_summary,ai_core_responsibilities,ai_benefits,ai_work_arrangement,ai_salary_min_value,ai_salary_max_value,ai_salary_currency,ai_salary_unit_text,url
```

**LinkedIn jobs (cheap): `valig/linkedin-jobs-scraper`**
```json
{"keywords": "Product Designer", "location": "United States", "limit": 20}
```
Fields: `title,companyName,location,experienceLevel,salary,description`. Descriptions are long, so read 10 per page.

## Inclusive-language replacements

| Avoid | Use instead | Why |
|---|---|---|
| rockstar, ninja, guru, wizard | skilled, expert | jargon that skews male and young |
| young, energetic, digital native, recent graduate | motivated, comfortable with digital tools | age bias (illegal in many places) |
| aggressive, dominant, competitive (about people) | ambitious, driven, persuasive | gender-coded |
| native English speaker | fluent / professional English | national-origin bias |
| culture fit | values alignment, culture add | used to exclude |
| he / she, chairman, salesman | you, they, chair, salesperson | gendered |
| must be able to lift / stand (when not essential) | the essential physical tasks only | disability bias |
| "X+ years" for every line | the skill itself, years only where essential | inflates requirements, excludes career changers |
| top-tier university / degree required (when not essential) | or equivalent experience | screens out capable candidates |

## Pay-transparency jurisdictions (posting must include a range)

Status as of December 2026. Laws change fast, so verify before relying on this, and note that thresholds (employer size, remote reach) vary.

- **US states:** California, Colorado, Hawaii, Illinois, Maryland, Massachusetts, Minnesota, New Jersey, New York, Vermont, Washington, plus Washington DC. Several cities as well (for example New York City, Jersey City, Cleveland, Columbus, Toledo).
- **EU:** the Pay Transparency Directive (2023/970) had to be in national law by 7 June 2026. Applicants must get the starting pay or range before the interview (many states require it in the ad), salary-history questions are banned, and job titles must be gender-neutral. Check the member state's transposition.
- **Canada:** British Columbia, Prince Edward Island, Newfoundland and Labrador, Ontario (from 1 January 2026).
- **UK:** no legal duty. Publishing a range is still best practice.

If a remote role can be filled from any of these places, include the range.
