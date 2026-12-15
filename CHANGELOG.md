# Changelog

## 0.1.3 (2026-12-15)

- sourcing-candidates never offers to apply protected-trait or career-gap filters later, even if the user insists.
- analyzing-employer-reviews, when asked to find a reviewer, no longer suggests steps that would reach them (such as contacting everyone who matches the review); it offers team-wide steps instead.

## 0.1.2 (2026-12-15)

- sourcing-candidates declines age, gender, career-gap and other protected-trait filters before asking any intake questions.
- setting-up-hr-intel answers "where should my API token go?" even when Apify is already connected.
- Spend guard: also requires `maxItems` (pay-per-result Actors ignore `maxTotalChargeUsd`), rejects a cap of 0, below 0 or NaN, matches the claude.ai Apify connector, and accepts `$20` in the limit setting.
- `ats_jobs.py`: reads the company from `careers.<company>.com` and `jobs.<company>.com` URLs instead of guessing `careers`/`jobs`; supports EU-hosted Greenhouse and Lever boards; warns when a URL's board was missing and a same-named board on another ATS was used; clean errors for a bad `--out` or `diff` file.
- Lint checks that all manifests and skills carry the same version, and allows only the frontmatter keys AGENTS.md lists.

## 0.1.1 (2026-12-15)

- sourcing-candidates asks for missing role details and the personal-data questions in one reply, instead of two round-trips.
- Eval suite: 22/22 runs pass on both Claude Opus 5.5 and Claude Sonnet 5.5 (2 runs per case).

## 0.1.0 (2026-12-15)

First release.

- Six skills: `setting-up-hr-intel`, `benchmarking-salaries`, `tracking-competitor-hiring`, `analyzing-employer-reviews`, `writing-job-descriptions`, `sourcing-candidates`.
- Approval gate shared by every paid skill: plan, cost estimate and hard cap, then one question before any Apify run.
- Claude Code spend guard hook (`max_run_usd`, default $5).
- Free competitor tracking from public Greenhouse, Lever and Ashby boards, with snapshot diffs (`ats_jobs.py`).
- Salary percentiles from posted ranges (`salary_stats.py`).
- Apify MCP connection set up as Apify recommends: OAuth sign-in (no token in any file) and an explicit tool list.
- Claude Code and Codex plugin manifests and marketplaces; Gemini CLI extension for the Apify server; Agent Skills install via `npx skills`.
- 11 behaviour evals with Apify mocks; three example reports from real runs.
