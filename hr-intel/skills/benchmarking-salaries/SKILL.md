---
name: benchmarking-salaries
description: Benchmarks pay for a role from live job postings (Indeed, LinkedIn, Glassdoor and competitor career sites) via Apify, and returns P10-P90 salary bands per location with sample sizes, sources and caveats. Use when the user asks what to pay, for a salary range, comp benchmark, market rate, offer check, pay band or pay-transparency range for a job title in one or more locations.
license: MIT
metadata:
  author: Yassine El Haddad
  version: 0.1.3
---

# Benchmarking salaries

Turn live job postings with published pay into a defensible salary band. Posted ranges are the most current public pay signal, and pay-transparency laws keep adding them. Be honest about limits: posted pay is not paid pay, and small samples are flagged.

Read `hr-intel.config.md` first if it exists (locations, currency, competitors, spend cap). If Apify tools are missing, follow the setting-up-hr-intel skill.

## Workflow

Copy this checklist and tick it off:

```
- [ ] 1. Scope: title(s), seniority, locations, currency
- [ ] 2. Free data: competitor career-site pay already saved or fetchable
- [ ] 3. Plan + estimate + ONE approval question
- [ ] 4. Run capped Actors, read lean fields
- [ ] 5. Clean: keep only postings that match the role and level
- [ ] 6. Compute bands with scripts/salary_stats.py
- [ ] 7. Report + save
```

**1. Scope.** You need a job title, a seniority level and at least one location. If the title or location is missing, ask in plain text and stop. If only seniority is unclear, ask one structured question (`Mid-level (Recommended)` / `Senior` / `Lead / staff` / `Entry`). Add 1–2 common title variants yourself (for example "Data Analyst" + "Business Intelligence Analyst") and list them in the plan.

**2. Free data first.** If competitors are in the config and use Ashby or Lever, their posted pay is free: run `python3 ../tracking-competitor-hiring/scripts/ats_jobs.py fetch <careers URL>` from this skill's folder (in Claude Code with `timeout: 600000`) (or use the tracking-competitor-hiring skill). Snapshots already in `hr-intel-data/competitors/` count too.

**3. Plan.** Default plan per location: Indeed, 100 postings. Offer the extras as separate options, not by default:
- Multi-board (LinkedIn + Indeed, salaries normalized), for thin markets
- Glassdoor job pay, a slower cross-check

Show the plan and ask as the gate below says.

**4. Run.** Use the inputs and `fields` lists in [reference.md](reference.md). Indeed needs the two-letter `country` code.

**5. Clean.** Read the titles you got back. Drop postings that clearly do not match the role or level (different job family, intern vs senior, staffing-agency placeholders). Say how many you dropped and why.

**6. Compute.** Write the kept rows as a JSON array to `hr-intel-data/salaries/<role>-<location>-<YYYY-MM-DD>.json`, each row `{"min", "max", "period", "currency", "source", "employer", "title", "location"}`. Then run:

```bash
python3 <this skill's folder>/scripts/salary_stats.py hr-intel-data/salaries/<file>.json
```

The script annualizes, removes duplicates and implausible ranges, and prints P10/P25/P50/P75/P90 of the range midpoints per currency. It flags samples under 10. Run it once per location. If you cannot run scripts, compute the same statistics with code execution. Only as a last resort compute by hand, and then say so in the report.

**7. Report.** Use this structure. Save to `hr-intel-reports/<YYYY-MM-DD>-salary-<role>.md` when files are allowed, and give a short summary in chat.

```markdown
# Salary benchmark: <Title, level> (<date>)

**Recommended band:** <currency> <P25>–<P75> (median <P50>), based on <n> postings with pay in <locations>.

| Location | n | P10 | P25 | P50 | P75 | P90 | Confidence |
|---|---|---|---|---|---|---|---|

## How to use this
- Competitive offer: aim at P50–P75. Hard-to-fill or senior: P75+.
- <one line on competitor pay if available>

## Method and caveats
Sources and dates; postings dropped and why; posted ranges, not actual pay; markets with pay-transparency laws are over-represented; P-values are of range midpoints.
```

<!-- hr-intel:gate:start -->
## Ask before you spend (required)

Paid Apify runs bill the user's Apify account. These rules apply to every `call-actor`:

1. **Free first.** Saved files, the config, public ATS boards, `search-actors` and `fetch-actor-details` cost nothing. Use them before any paid run.
2. **Plan, estimate, ask.** Before a paid run, show a short plan: for each run the Actor, the input in plain words, max items, the estimated cost (items × price + start fee, from the cost table in this skill) and the hard cap (2 × estimate, at least the Actor's minimum cap, never above the user's spend cap). Then ask ONE question, recommended option first, for example `Run it (~$0.12, cap $0.25) (Recommended)` / `Smaller sample (~$0.04)` / `Change the scope`.
3. **Use the question tool.** Claude Code: `AskUserQuestion`. Other agents: their equivalent (`ask_user`, `request_user_input`, `askQuestions`, `question`). If there is none, make the question the last paragraph of your reply as a numbered list with the recommended option marked, then stop and wait. Never start a paid run without a yes from the user in this conversation.
4. **Always cap.** Pass `callOptions: {"maxTotalChargeUsd": <cap>, "maxItems": <max items>}` on every `call-actor`.
5. **One approval per plan.** A yes covers exactly the runs listed. Ask again if you add a run, raise a count or the total grows.
6. **Read lean.** `call-actor` returns a run summary and dataset ID, not the data. If the run is still going after `waitSecs: 45`, poll `get-actor-run` with `waitSecs: 45` and tell the user it is still running. Read results with `get-dataset-items` using the `fields` list from this skill's reference and `limit` ≤ 50 per page. Read each page once and keep notes as you go. Never read whole items.
7. **Report the spend.** Close with the items used and the estimated charge. Exact charges are in Apify Console → Runs.
<!-- hr-intel:gate:end -->

## Cost table (Apify free/Starter tier)

| Actor | Price | Typical run | Minimum cap |
|---|---|---|---|
| `valig/indeed-jobs-scraper` | $0.0001/job + $0.001 start | 100 jobs ≈ $0.01 | $0.05 |
| `openclawai/job-board-scraper` | ≈ $0.005/job | 30 jobs ≈ $0.15 | $0.30 |
| `memo23/apify-glassdoor-reviews-scraper` (jobs mode) | $0.00475/job + $0.005 start | 30 jobs ≈ $0.15 | $0.20 |

About 60% of Indeed postings carry pay (measured December 2026 on US data). LinkedIn job pages rarely do (about 5%), so do not use LinkedIn alone for pay.
