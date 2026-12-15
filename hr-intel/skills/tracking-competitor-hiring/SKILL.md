---
name: tracking-competitor-hiring
description: Tracks what competitors are hiring for. Snapshots their open roles from public career sites (Greenhouse, Lever, Ashby; free) or LinkedIn and ATS feeds via Apify, then reports hiring by function, seniority and location, posted pay, and changes since the last snapshot. Use when the user asks what a competitor is hiring for, wants hiring signals, talent-market moves, expansion or hiring-freeze signs, or a weekly competitor hiring report.
license: MIT
metadata:
  author: Yassine El Haddad
  version: 0.1.2
---

# Tracking competitor hiring

Open roles are a public, near-real-time signal of a company's plans: new teams, new offices, freezes, pay pressure. Collect them as cheaply as possible, compare with last time, and say what it means for the user's hiring.

Read `hr-intel.config.md` first if it exists (competitors, careers URLs, spend cap).

## Workflow

```
- [ ] 1. Pick competitors (config, or ask: names + careers URLs)
- [ ] 2. Free snapshot from public ATS boards
- [ ] 3. Paid fallback only for companies without a public board (approval)
- [ ] 4. Diff against the previous snapshot
- [ ] 5. Report signals + implications, save
```

**1. Competitors.** Use the config list. If there is none, ask for up to 5 names and their careers page URLs in plain text and stop. A careers URL makes the free path far more likely to work.

**2. Free snapshot.** For each competitor run:

```bash
python3 <this skill's folder>/scripts/ats_jobs.py fetch "<careers URL or company name>"
```

In Claude Code, give this Bash call `timeout: 600000`: a big board can take a minute to answer, and a name tries several boards. It tries Greenhouse, Lever and Ashby (EU-hosted Greenhouse and Lever too), prints a compact summary (totals, departments, locations, posted pay, newest roles) and saves a snapshot to `hr-intel-data/competitors/<board>-<date>.json`. Exit code 3 means no public board was found; exit code 4 means the board did not answer, so retry once rather than guessing. When you passed a company name instead of a URL, or the output starts with `WARNING`, check that the roles and locations match that company, because a guessed board name can belong to another company. Save the board URL that worked back into the config.

No script runtime (chat apps)? Fetch the public endpoints in [reference.md](reference.md) with any web-fetch tool and summarize them the same way. These calls are free.

**3. Paid fallback.** For companies with no public board (Workday, SuccessFactors, iCIMS, custom sites), plan one Apify run per company from [reference.md](reference.md). The ATS feed is the default: complete and tagged by function and seniority. LinkedIn jobs is the cheap option. Ask as the gate below says, offering both with their costs.

**4. Diff.** If an earlier snapshot of the same company exists in `hr-intel-data/competitors/`, run:

```bash
python3 <this skill's folder>/scripts/ats_jobs.py diff <older.json> <newer.json>
```

**5. Report.** Read the signals; don't just list jobs. Save to `hr-intel-reports/<YYYY-MM-DD>-competitor-hiring.md` when files are allowed.

```markdown
# Competitor hiring: <date>

| Company | Open roles | Change | Top functions | Top locations | Posted pay |
|---|---|---|---|---|---|

## Signals
- <Company>: <signal> (evidence: <counts, titles, dates>)

## What it means for us
- Talent we compete for: <roles where they and we hire the same profiles, in the same places>
- Pay pressure: <their posted ranges vs our band, if known>
- Opportunities: <freezes, closed teams, layoffs = candidates to approach>

## Method
Sources per company (free board or Actor), snapshot dates, what was not covered.
```

Signals worth calling out:
- A new location with 3 or more roles (expansion)
- Leadership hires in a new function (a new team)
- A sharp drop in open roles (a freeze)
- A cluster of roles that matches the user's open roles (direct competition for talent)
- Posted pay above the user's band

Label each one as an inference and give its evidence.

## Keep it running

Suggest a weekly re-run so the diffs build up. In Claude Code, `/schedule` can run "Run tracking-competitor-hiring for the competitors in hr-intel.config.md" every Monday. Free boards cost nothing to repeat. Paid fallbacks repeat their cost, so say so.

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

| Source | Price | Typical run | Minimum cap |
|---|---|---|---|
| Public Greenhouse / Lever / Ashby boards | free | whole board | none |
| `fantastic-jobs/career-site-job-listing-api` | $0.012/job + $0.01 start | 50 jobs ≈ $0.61 | $0.15 |
| `valig/linkedin-jobs-scraper` | $0.0004/job + $0.001 start | 100 jobs ≈ $0.04 | $0.05 |
| `harvestapi/linkedin-company` (headcount, followers) | $0.004/company | 5 companies ≈ $0.02 | $0.05 |
