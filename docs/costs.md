# Costs

HR Intel itself is free (MIT). Paid runs bill your Apify account per result ("pay per event"). The free Apify plan includes $5 of usage each month. Prices below were checked on 2026-12-15 for the free and Starter tiers; higher Apify plans get small discounts. Each skill carries the same table and shows an estimate before every run.

| Actor | Used by | Price | Example | Measured |
|---|---|---|---|---|
| [`valig/indeed-jobs-scraper`](https://apify.com/valig/indeed-jobs-scraper) | salaries | $0.0001/job + $0.001 start | 150 postings ≈ $0.02 | ~60% of US postings carry pay |
| [`openclawai/job-board-scraper`](https://apify.com/openclawai/job-board-scraper) | salaries | ≈ $0.005/job | 30 postings ≈ $0.15 | salaries normalized to annual |
| [`memo23/apify-glassdoor-reviews-scraper`](https://apify.com/memo23/apify-glassdoor-reviews-scraper) | reviews, salaries | $0.00475/item + $0.005 start | 100 reviews ≈ $0.48 | add-ons off (they cost more) |
| [`memo23/apify-indeed-reviews-ppr`](https://apify.com/memo23/apify-indeed-reviews-ppr) | reviews | $0.0015/review | 100 reviews ≈ $0.15 | |
| [`fantastic-jobs/career-site-job-listing-api`](https://apify.com/fantastic-jobs/career-site-job-listing-api) | competitors, JDs | $0.012/job + $0.01 start | 20 postings ≈ $0.25 | AI-extracted skills and pay |
| [`valig/linkedin-jobs-scraper`](https://apify.com/valig/linkedin-jobs-scraper) | competitors, JDs | $0.0004/job + $0.001 start | 100 postings ≈ $0.04 | ~5% carry pay |
| [`harvestapi/linkedin-profile-search`](https://apify.com/harvestapi/linkedin-profile-search) | sourcing | $0.10/page of 25; +$0.004/full profile; +$0.01 with email | map of 6 segments ≈ $0.60 | caps under $0.30 can stop before page 1 |
| [`harvestapi/linkedin-company-employees`](https://apify.com/harvestapi/linkedin-company-employees) | sourcing | $0.004/profile + $0.02 start | 25 people ≈ $0.12 | |
| [`harvestapi/linkedin-company`](https://apify.com/harvestapi/linkedin-company) | competitors, sourcing | $0.004/company | 5 companies ≈ $0.02 | |
| Greenhouse, Lever, Ashby public APIs | competitors, salaries | free | whole boards | |

**The agent's model usage is extra.** Skills read short field lists in pages of up to 50 items to keep this down. In testing, a full salary benchmark (two runs, 150 postings, cleaning, stats, report) used about $1.30 of Claude Opus API-priced usage in Claude Code, and $0.02 on Apify. On a Claude subscription this counts toward your plan's usage instead.

**Controls:**
- Every run passes `maxTotalChargeUsd` (2 × the estimate, at least the Actor's minimum, never above your limit) and `maxItems` (pay-per-result Actors ignore the dollar cap).
- Claude Code: a hook blocks any run missing either cap or above your limit (`/plugin configure hr-intel`, default $5).
- Apify Console → Settings → Limits lets you set a monthly account-wide spending limit.
- Exact charges per run: Apify Console → Runs.

Prices change. When an Actor's price changes, its table row is updated in a release; open an issue if you spot a difference.
