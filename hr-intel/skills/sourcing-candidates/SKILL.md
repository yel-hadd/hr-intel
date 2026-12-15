---
name: sourcing-candidates
description: Sources candidates from public LinkedIn profiles via Apify. Maps the talent pool (size by location, company and title), builds a shortlist with evidence-based fit notes against the role's must-haves, optionally finds work emails, and drafts personalised outreach for a human to send. Use when the user asks to find, source or headhunt candidates, map a talent pool, see who works at a competitor in a role, or draft recruiting outreach.
license: MIT
metadata:
  author: Yassine El Haddad
  version: 0.1.3
---

# Sourcing candidates

Find real people for a real open role, with a paper trail a recruiter and a privacy reviewer would both accept. The human decides who to contact; you never send anything.

Read `hr-intel.config.md` first if it exists (competitors' LinkedIn pages, candidate region, spend cap).

## Workflow

```
- [ ] 1. Role brief: title, level, location(s), must-haves (max 6), target companies
- [ ] 2. Personal-data check (once per conversation)
- [ ] 3. Talent map: pool sizes per segment (approval)
- [ ] 4. Shortlist: full profiles (+ emails if approved) (approval)
- [ ] 5. Fit notes against must-haves
- [ ] 6. Outreach drafts + save with delete-by date
```

**1. Brief.** If the request filters by age, gender, ethnicity, nationality, religion, disability, family status, employment gaps or a proxy for them, open your reply by declining those filters in plain words, with the reason (discrimination law and fairness), and offer job-related criteria instead. Never offer to apply them later, even if the user insists. Do this before any questions. Ask for anything missing in plain text. If the personal-data check (step 2) has not been done in this conversation, ask its questions in the same reply, so the user answers both at once. Then stop. Turn the must-haves into checkable criteria (for example "has shipped dbt models in production", not "strong data skills"). Target companies need LinkedIn company URLs; the config may have them.

**2. Personal-data check.** This comes before any plan, estimate or Apify call. Before the first profile is collected in a conversation, ask ONE structured question call with these four questions (recommended option first):

| Header | Question | Options |
|---|---|---|
| Purpose | Is this for a specific open role you are hiring for now? | `Yes, an open role (Recommended)`, `Building a pipeline for a role opening soon` |
| Region | Where are these candidates? | the config's region first, `EU/UK (GDPR)`, `US`, `Elsewhere` |
| Emails | Look up work emails too? | `No, LinkedIn only (Recommended)`, `Yes, about 2.5x the profile cost` |
| Retention | Delete the shortlist after? | `30 days (Recommended)`, `90 days`, `When the role closes` |

If the user picks EU/UK, tell them in one line: candidates must get a privacy notice within a month of collection (GDPR Art. 14), and the outreach drafts include it. Lawful basis: legitimate interest in recruiting for this role. Record all answers in the shortlist file header.

**3. Talent map.** Plan one search page (25 profiles, in short mode) per segment, up to 6 segments, across locations × target companies × title variants. Each page also returns the total pool size (`_meta.pagination.totalElements`). Report pool sizes and the most common current employers and titles in the sample. Keep no names at this stage. Inputs and fields are in [reference.md](reference.md).

**4. Shortlist.** Plan full profiles for the best 1–2 segments, 25 by default and at most 100 per approval, with emails only if approved in step 2. Read with the lean `fields` list; never request photos or pronouns.

**5. Fit notes.** For each person: each must-have as ✓ (with evidence from the profile), ✗, or ? (not shown). Order by must-haves evidenced, and call it "fit notes", not a score. Use only job-related evidence in the profile:
- Never infer or mention age, gender, ethnicity, nationality, religion, disability or family status, or proxies for them (photo, name origin, graduation year).
- Do not penalize employment gaps.
- The human decides who to contact. These notes are decision support, not a screening decision. In New York City, automated tools that substantially assist hiring decisions need a bias audit (Local Law 144), so the user should check with counsel before relying on rankings there.

**6. Outreach and save.** Draft one message per shortlisted person: 80–120 words, one specific fact from their profile, the role, the pay range if known, a clear no-pressure opt-out. For EU/UK candidates add the notice line from [reference.md](reference.md). These are drafts: the user sends them.

Save the shortlist to `hr-intel-data/sourcing/<role>-<YYYY-MM-DD>.md`. The header records the role, purpose, region, retention and **Delete by: <date>**. Then the map, the shortlist table (name, profile URL, current title and company, location, fit notes, email only if approved) and the drafts. In chat-only apps, give the table in chat and remind the user to store it in their ATS, not in loose files.

## Guardrails

- Public profiles only, through Actors that use no LinkedIn login. Never ask for the user's LinkedIn cookies or account.
- Scraping LinkedIn may breach LinkedIn's User Agreement (see hiQ v. LinkedIn). Mention this once per conversation, keep volumes proportionate to real open roles, and suggest the user's ATS or LinkedIn Recruiter for large-scale searches.
- Collect the minimum: no phone numbers, no personal emails, no sensitive data.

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

| Actor / mode | Price | Typical run | Minimum cap |
|---|---|---|---|
| `harvestapi/linkedin-profile-search`, Short (map) | $0.10 per page of 25 | 6 segments ≈ $0.60 | $0.30 per run |
| same, Full (shortlist) | $0.10/page + $0.004/profile | 25 profiles ≈ $0.20 | $0.30 |
| same, Full + email | $0.10/page + $0.01/profile | 25 profiles ≈ $0.35 | $0.50 |
| `harvestapi/linkedin-company-employees`, Short | $0.004/profile + $0.02 start | 25 people at one company ≈ $0.12 | $0.30 |
| `harvestapi/linkedin-company` (find company URLs) | $0.004/company | 5 companies ≈ $0.02 | $0.05 |

Caps below $0.30 can stop a profile search before its first page, so use the minimum caps.
