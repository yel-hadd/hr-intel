---
name: analyzing-employer-reviews
description: Analyzes employee reviews of the user's company and its competitors from Glassdoor and Indeed via Apify. Finds the themes that drive ratings, trends over time, where competitors beat the user as an employer, a ranked action plan, and draft responses. Use when the user asks about employer brand, Glassdoor or Indeed reviews, employee sentiment, why people leave, employer reputation versus competitors, or review responses.
license: MIT
metadata:
  author: Yassine El Haddad
  version: 0.1.3
---

# Analyzing employer reviews

Reviews explain why candidates say no and why employees leave. Turn them into evidence: themes with counts, trends, comparisons and actions. Never try to identify a reviewer.

Read `hr-intel.config.md` first if it exists (company, competitors, review page URLs, spend cap).

## Workflow

```
- [ ] 1. Companies + review pages (free lookup)
- [ ] 2. Plan, estimate, ONE approval question
- [ ] 3. Run capped Actors, read lean fields
- [ ] 4. Code every review with the theme codebook
- [ ] 5. Compare, trend, prioritize
- [ ] 6. Report + optional draft responses, save
```

**1. Companies and pages.** Default to the user's company and up to 2 competitors from the config. Indeed accepts company names directly. Glassdoor needs the company's reviews URL (`https://www.glassdoor.com/Reviews/<Name>-Reviews-E<id>.htm`). Find it with a free web search (`<company> Glassdoor reviews`), confirm it is the right employer, and save it to the config.

**2. Plan.** Default: the 100 most recent reviews per company from Indeed. Glassdoor is a separate option with its own cost, because its reviews are richer (sub-ratings, CEO approval, advice to management). For a trend you need at least 100 reviews per company. Show the plan and ask as the gate below says.

**3. Run.** Use the inputs and `fields` in [reference.md](reference.md). Keep every paid add-on off (`reviewInsights`, `painPointAnalysis`, `enrichEmails`): you do the analysis, and they cost up to 10 times more.

**4. Code.** Tag each review's pros and cons with the themes in [reference.md](reference.md). For a long run, work page by page and keep running counts rather than holding every review in memory.

**5. Analyze.**
- Theme table per company: % of reviews that mention the theme as a con and as a pro, plus the net score (pro − con).
- Trend: the last 6 months against the 6 months before, for rating and for the top 3 themes.
- Gaps: themes where a competitor is clearly better (10 points or more), which are reasons candidates choose them.
- Segments: current vs former employees, and the top role families if the data allows.
- Recommend at most 5 actions, ranked by impact (theme share × rating gap) and effort. Each action needs a metric to watch.

**6. Report.** Save to `hr-intel-reports/<YYYY-MM-DD>-employer-reviews.md` when files are allowed.

```markdown
# Employer reviews: <Company> vs <competitors> (<date>)

**Bottom line:** <2 sentences>

| Company | Reviews analyzed | Avg rating (sample) | Trend | Top con theme | Top pro theme |
|---|---|---|---|---|---|

## Themes (% of reviews)
| Theme | <Company> con / pro | <Comp 1> con / pro | ... |

## What candidates hear about us
<3–5 bullets with a short quote each, under 20 words, no names>

## Action plan
| # | Action | Theme | Why (evidence) | Effort | Metric |

## Method
Sources, review dates covered, sample sizes, what the sample can't show.
```

**Draft responses (optional).** If asked, draft replies to 3 recent critical reviews: thank the reviewer, name the issue, state the real action, offer a channel. Keep each under 80 words and never defensive. These are drafts only: never post anything, and say the user must review them.

## Guardrails

- Samples are recent reviews, not the whole history. Say so beside every rating.
- Paraphrase, or quote fewer than 20 words. Never guess who wrote a review, and never combine fields to narrow it down. If asked to find a reviewer, decline, and do not suggest steps that would reach them, such as contacting the people who match the review's details. Offer team-wide steps instead: a public reply, an anonymous survey, or a look at the theme.
- Report demographic sub-ratings only if the data provides them in aggregate. Never infer them.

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
| `memo23/apify-indeed-reviews-ppr` | $0.0015/review | 100 reviews ≈ $0.15 | $0.10 |
| `memo23/apify-glassdoor-reviews-scraper` | $0.00475/review + $0.005 start | 100 reviews ≈ $0.48 | $0.15 |
