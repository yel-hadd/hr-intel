<!-- Real output of analyzing-employer-reviews, run headless in Claude Code on 2026-12-15: 100 public Indeed reviews, about $0.14 Apify spend. Short quotes, no reviewer details. -->

# Employer reviews: HubSpot vs Salesforce (2026-12-15)

**Bottom line:** In this sample, Salesforce reviewers are happier. They rate it 3.8 against HubSpot's 3.5, and among 2026 reviews only it's 3.8 against 2.8. HubSpot's biggest problems are targets and quotas, workload, leadership and managers. Both companies get praise for culture and pay, but Salesforce gets more of it on both. Salesforce's main weak spot is job security (layoffs and restructuring).

| Company | Reviews analyzed | Avg rating (recent sample, not all-time) | Trend | Top con theme | Top pro theme |
|---|---|---|---|---|---|
| HubSpot | 49 (Mar 2023 – Nov 2026) | 3.45 · 2026 only: 2.8 (n=10) | Not measurable (n too small); 2026 reviews look worse than older ones | Targets & quotas (31%) | Culture & people (49%) |
| Salesforce | 48 (Feb – Dec 2026) | 3.79 | Not measurable (one 10-month window) | Job security (19%) | Culture & people (60%) |

Share of reviews: 33% of HubSpot reviews give 1–2 stars, against 15% for Salesforce. 57% of HubSpot reviews give 4–5 stars, against 71% for Salesforce.

## Themes (% of reviews: con / pro / net)
| Theme | HubSpot | Salesforce | Gap (net) |
|---|---|---|---|
| Targets & quotas | 31 / 0 / −31 | 15 / 0 / −15 | SF +16 |
| Leadership & strategy | 29 / 10 / −18 | 17 / 12 / −4 | SF +14 |
| Workload & balance | 27 / 4 / −22 | 15 / 8 / −6 | SF +16 |
| Manager | 22 / 4 / −18 | 15 / 17 / +2 | SF +20 |
| Culture & people | 18 / 49 / +31 | 12 / 60 / +48 | SF +17 |
| Pay & benefits | 14 / 37 / +22 | 4 / 48 / +44 | SF +22 |
| Job security | 10 / 0 / −10 | 19 / 2 / −17 | HS +7 |
| Growth | 4 / 22 / +18 | 15 / 35 / +21 | ≈ |
| Work model | 0 / 16 / +16 | 0 / 10 / +10 | HS +6 |
| Onboarding & enablement | 8 / 10 / +2 | 2 / 4 / +2 | ≈ |
| Inclusion & belonging | 6 / 4 / −2 | 6 / 8 / +2 | ≈ |

Top issues (15% or more of reviews): for HubSpot, targets & quotas, leadership, workload, managers and culture. For Salesforce, job security, plus leadership, workload, managers, growth and targets & quotas, each at about 15%.

## What candidates hear
**HubSpot**
- Quotas and territory: "most people coming off of ramp definitely struggle"; success depends on the account list you're given.
- Performance culture: since 2024, many say expectations went up while pay and perks went down, and unlimited PTO was dropped.
- Leadership: 2026 reviewers describe leadership as disconnected and unsure about AI strategy, and say talent is leaving.
- Still a draw: "Great culture, love my teammates"; benefits, remote work and learning get regular praise.

**Salesforce**
- Pay, benefits and people are the main praise, mentioned in roughly half of reviews.
- Experience depends on your manager and team: "your overall satisfaction will heavily depend on the luck of the draw with your direct manager."
- Layoffs and restructuring: "layoffs are too frequent"; leadership churn causes uncertainty.
- Sales: metrics and territories seen as unrealistic and luck-driven, especially for BDRs.

## Segments
- HubSpot: current employees 3.38 (n=16), former 3.48 (n=33). Current staff are no happier than people who left, which is a warning sign.
- Salesforce: current employees 4.17 (n=23), former 3.44 (n=25).
- Sales roles (AE, BDR, SDR) account for most of the quota complaints at both companies. Support roles account for most HubSpot workload and metrics complaints in 2023–2024.

## Takeaways (company not specified, so these are framed as what the gaps imply)
| # | Action | Theme | Why (evidence) | Effort | Metric |
|---|---|---|---|---|---|
| 1 | HubSpot: review how quotas and territories are set and assigned, and publish attainment figures | Targets & quotas | 31% con vs 15% at SF; ramp and book quality cited repeatedly | Med | % of reps at quota; quota mentions in reviews |
| 2 | HubSpot: train and assess managers (micromanagement, favoritism) | Manager | Net −18 vs +2 at SF (20-pt gap) | Med | Manager score in engagement survey |
| 3 | HubSpot: explain the strategy and AI direction clearly from the top | Leadership | 29% con; recent reviews mention it most | Low | Leadership con share in next 50 reviews |
| 4 | Salesforce: be open about how restructuring decisions are made, and protect team stability | Job security | 19% con, the top SF issue | High | Job security con share |
| 5 | Anyone hiring against SF: compete on stability and remote work, not pay | Pay / Work model | SF wins pay by 22 pts net; HS is ahead on security and remote | Low | Offer acceptance rate vs SF |

## Method
- Source: Indeed reviews (all countries), the 50 most recent per company, scraped on 2026-12-15 with `memo23/apify-indeed-reviews-ppr`.
- Excluded 3 off-topic items: 1 HubSpot product review, 1 Salesforce interview review, and 1 review for a different company that was filed under Salesforce. Final n: HubSpot 49, Salesforce 48.
- One reviewer coded the themes by hand from the pros, cons and body text, using the 11-theme codebook. Each theme counts once per side per review.
- Limits: HubSpot gets far fewer Indeed reviews, so its 50 most recent go back to March 2023, while Salesforce's cover only 2026. The headline gap partly reflects different time periods; the 2026-only figures (2.8 vs 3.8, HubSpot n=10) are the fairest like-for-like comparison but come from very few reviews. There's no Glassdoor data, no all-time averages and no trend. The sample is too small for role-level splits beyond broad patterns.
