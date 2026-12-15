# Salary sources: inputs and fields

Pass these inputs to `call-actor` and these `fields` to `get-dataset-items`, as given. Map each item to a stats row as shown.

## Indeed (default): `valig/indeed-jobs-scraper`

Input:
```json
{"country": "us", "title": "Data Analyst", "location": "Austin, TX", "limit": 100}
```
`country` is the two-letter code (`us`, `uk`, `de`, `fr`, `ca`, `au`, `in`, `nl`, `es`, `ie` ...). `location` is a city or region in that country. One run per country.

Fields:
```
title,employer.name,location.city,location.admin1Code,baseSalary.min,baseSalary.max,baseSalary.unitOfWork,baseSalary.currencyCode,datePublished,url
```
Row: `min=baseSalary.min, max=baseSalary.max, period=baseSalary.unitOfWork, currency=baseSalary.currencyCode, source="indeed", employer=employer.name`. Skip items without `baseSalary.min` and `baseSalary.max`.

## Multi-board (optional): `openclawai/job-board-scraper`

Input:
```json
{"searchTerm": "Data Analyst", "location": "Austin, TX", "sites": ["linkedin", "indeed"], "maxResults": 15, "enforceAnnualSalary": true}
```
`maxResults` is per site. For a non-US search add `"countryIndeed"`: a country name or two-letter code (`uk`, `germany`, `canada`, `india` ...). Glassdoor and ZipRecruiter sites take 1–3 minutes each; leave them out unless asked.

Fields:
```
site,title,company,location,salary_min,salary_max,salary_interval,salary_currency,salary_source,date_posted,job_url
```
Row: `min=salary_min, max=salary_max, period=salary_interval, currency=salary_currency, source="multi-"+site, employer=company`.

## Glassdoor job pay (optional cross-check): `memo23/apify-glassdoor-reviews-scraper`

Input. The add-ons stay off because they cost extra, and you do the analysis yourself:
```json
{"command": "jobs", "searchKeyword": "Data Analyst", "searchLocation": "Austin, TX", "maxItems": 30, "compact": true,
 "reviewInsights": false, "painPointAnalysis": false, "enrichEmails": false}
```
Fields:
```
jobTitle,company,location,salaryMin,salaryMax,salaryMedian,salaryPeriod,salaryCurrency,ageInDays,url
```
Row: `min=salaryMin, max=salaryMax, period=salaryPeriod, currency=salaryCurrency, source="glassdoor", employer=company`. This search is slow (about 1 minute) and often returns fewer items than asked.

## Competitor career sites (free)

Ashby and Lever boards publish pay on many postings. Run `python3 ../tracking-competitor-hiring/scripts/ats_jobs.py fetch <careers URL>` from this skill's folder and map each job's `pay` object as `{min, max, period: interval, currency, source: "<company> careers"}`.
