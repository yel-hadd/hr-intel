# Sourcing inputs, fields and notice text

## Talent map: `harvestapi/linkedin-profile-search` (Short)

One run per segment, one page each:
```json
{"searchQuery": "Data Analyst", "locations": ["Austin, Texas"], "currentCompanies": ["https://www.linkedin.com/company/hubspot"],
 "profileScraperMode": "Short", "takePages": 1, "maxItems": 25}
```
- `locations`: LinkedIn place names in full ("United Kingdom", not "UK", which LinkedIn reads as Ukraine).
- Optional filters: `currentJobTitles` (list), `seniorityLevelIds` (`"110"` Entry, `"120"` Senior, `"130"` Strategic, `"210"` Experienced Manager, `"220"` Director), `yearsOfExperienceIds` (`"3"` 3–5 years, `"4"` 6–10 years, `"5"` 10+ years).
- `searchQuery` supports LinkedIn operators: `"data analyst" OR "BI analyst"`.

Read in two passes:
1. Pool size: `fields: "_meta.pagination.totalElements"`, `limit: 1`.
2. Sample: `fields: "currentPositions,location.linkedinText"`, `limit: 10`. `currentPositions` is a list (title, companyName, tenure, a long description); use only title and company. A dotted path into a list returns nothing, so request the whole list.

Pool size = `totalElements`. LinkedIn caps visible results at 100 pages; say "2,500+" when `totalPages` is 100.

## Shortlist: `harvestapi/linkedin-profile-search` (Full)

Same input with `"profileScraperMode": "Full"` (or `"Full + email search"` only if emails were approved), and `maxItems` set to the shortlist size.

Fields (never add `photo`, `profilePicture`, `pronoun`):
```
firstName,lastName,headline,linkedinUrl,location.linkedinText,openToWork,currentPosition,experience,skills,education,about,emails
```
Read 10 per page: experience entries are long.

## People at a given company: `harvestapi/linkedin-company-employees`

```json
{"companies": ["https://www.linkedin.com/company/hubspot"], "jobTitles": ["Data Analyst"], "locations": ["United States"],
 "profileScraperMode": "Short ($4 per 1k)", "maxItems": 25}
```
Fields: `_meta.pagination.totalElements,firstName,lastName,linkedinUrl,currentPositions,location.linkedinText` (`limit` 10).

## Company URLs: `harvestapi/linkedin-company`

`{"searches": ["HubSpot", "Klaviyo"]}`, fields `name,linkedinUrl,employeeCount`. Confirm the match (name, size, website) before using it.

## EU/UK notice line (append to outreach)

> I found your public LinkedIn profile while looking for <role> candidates for <company>. We keep your name, profile link and work history only to consider you for this role, and we'll delete them by <date> unless you'd like to stay in touch. Reply "no thanks" and we'll delete them right away. Privacy details: <privacy notice URL>.
