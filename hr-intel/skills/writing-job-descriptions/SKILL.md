---
name: writing-job-descriptions
description: Writes job descriptions grounded in live market data. Pulls 15-25 comparable postings via Apify to find the skills, requirements, benefits and pay range the market actually lists, then drafts a clear, inclusive JD with a compliant pay range and a market comparison. Use when the user asks to write, rewrite, review or benchmark a job description, job ad, job posting or role profile, including when they want no market data, since it also applies inclusive-language, requirements and pay-transparency checks.
license: MIT
metadata:
  author: Yassine El Haddad
  version: 0.1.3
---

# Writing job descriptions

A good JD sells the job to the right people and screens out the wrong ones. Ground it in what comparable employers actually ask for and pay, cut requirement inflation, and keep it inclusive and legally sound.

Read `hr-intel.config.md` first if it exists (company, locations, currency, spend cap).

**No brief, no draft:** if the title, level or location/remote policy is unknown, your entire reply is the questions for the user. Do not write a draft or a template with placeholders.

## Workflow

```
- [ ] 1. Brief: title, level, location/remote, team, must-haves, pay band
- [ ] 2. Market pull: plan, estimate, ONE approval question
- [ ] 3. Market digest: skills, requirements, benefits, pay
- [ ] 4. Draft the JD
- [ ] 5. Check: requirements, language, pay transparency
- [ ] 6. Deliver JD + market comparison, save
```

**1. Brief.** You need a title, a level, a location or remote policy, and what the person will own. If any is missing, ask for all missing items in one plain-text message and end your turn. Do not draft a JD, even a placeholder one, until you have them. Ask for the pay band too. If they have none, offer the benchmarking-salaries skill or the market pay from step 3.

**2. Market pull.** Default: the ATS feed (20 comparable postings from employers' own career sites, already structured into skills, requirements and pay). Cheap option: LinkedIn jobs (full text, more reading). Inputs and fields are in [reference.md](reference.md). Show the plan and ask as the gate below says. If the user declines spending, write from the brief alone and say the JD is not market-checked.

**3. Market digest.** From the postings, count:
- Skills and tools mentioned (% of postings)
- Typical must-haves and years of experience
- Benefits offered
- Pay ranges, where posted

Keep the top 10 skills, flag anything 60% or more of postings ask for that the brief lacks, and flag brief requirements that under 20% of postings ask for.

**4. Draft.** Use this structure, in plain words, under 600 words:

```markdown
# <Title> (<Level>), <Location / Remote>
**Pay:** <currency> <min>–<max> <+ bonus/equity if any> · <employment type>

## Why this role matters        (2–3 sentences: the problem and the impact)
## What you'll do               (4–6 outcome-based bullets)
## What you'll bring            (max 6 must-haves, each testable)
## Nice to have                 (max 4)
## What we offer                (pay, benefits, growth, work model)
## How we hire                  (steps and timeline; accommodations line)
<EEO / equal-opportunity statement placeholder for the user's legal text>
```

**5. Check.** Use [reference.md](reference.md):
- **Requirements:** 6 must-haves at most. Swap years-of-experience for skills where you can. No degree requirement unless the role really needs it.
- **Language:** replace the flagged terms from the inclusive-language list. Use gender-neutral titles, "you" voice, and no superlatives like "rockstar".
- **Pay transparency:** if the role or any applicant is in a listed jurisdiction, the posting must show a good-faith range. Flag if it is missing or far too wide.

**6. Deliver.** Give the JD, then a short market comparison table (their brief vs the market: skills, years, pay), the changes you made and why, and open questions. Save to `hr-intel-reports/<YYYY-MM-DD>-jd-<title>.md` when files are allowed. Not legal advice: the user's counsel should approve the final legal text.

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
| `fantastic-jobs/career-site-job-listing-api` | $0.012/job + $0.01 start | 20 jobs ≈ $0.25 | $0.15 |
| `valig/linkedin-jobs-scraper` | $0.0004/job + $0.001 start | 20 jobs ≈ $0.01 | $0.05 |
