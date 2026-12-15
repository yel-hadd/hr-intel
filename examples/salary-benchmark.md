<!-- Real output of benchmarking-salaries, run headless in Claude Code on 2026-12-15. Apify spend: about $0.02. -->

# Salary benchmark: Data Analyst, mid-level (2026-12-15)

**Recommended band:** USD 80.0k–96.0k (median 85.0k), based on 13 Indeed postings with pay in the Denver metro, CO.

| Location | n | P10 | P25 | P50 | P75 | P90 | Confidence |
|---|---|---|---|---|---|---|---|
| Denver metro, CO | 13 | 74.1k | 80.0k | 85.0k | 96.0k | 99.3k | Low–medium (n just above 10) |

Median posted range: 75.0k (min) to 100.0k (max).

## How to use this
- Competitive offer: aim at P50–P75 (85k–96k). Hard-to-fill or strong SQL/BI tooling: P75+ (~96k–100k).
- No competitor career-site pay available (no hr-intel config with competitors).
- For context (excluded from the band): entry-level postings (Junior, Data Analyst I, Associate) sat at 45k–90k, and senior postings at 100k–155k+.

## Method and caveats
- Source: Indeed (`valig/indeed-jobs-scraper`), pulled 2026-12-15. Searches: "Data Analyst" (100 postings) and "Business Intelligence Analyst" (50 postings), Denver, CO.
- 150 postings were pulled, about 120 unique after removing overlap between the two searches. About 105 listed pay. 13 were kept.
- Dropped:
  - Off-level: Junior, I, Associate, Senior, Sr, Lead, Staff, III.
  - Different job family: business, systems, financial, QA, crime, HR, audit, compliance, GEOINT, contracts and similar analysts.
  - Data-ops roles, not analytics: data exchange / claims ops, data-center capacity.
  - Outside the metro: Greeley.
  - Stale: one posting from Nov 2025.
  - No pay listed.
- These are posted ranges, not actual pay. Colorado's pay-transparency law (EPEWA) means nearly all CO postings list a range, so coverage is good but ranges can be wide.
- P-values are of range midpoints. One hourly posting was annualized by the script.
- The sample is small. Treat P10 and P90 as rough.
