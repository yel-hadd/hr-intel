# HR Intel

**Live labor-market data for Claude, Codex and other AI agents.** Benchmark salaries from real job postings, track what competitors are hiring for, compare employer reviews, write market-grounded job descriptions and map talent pools. Six skills on top of the [Apify](https://apify.com) MCP server, with a human approval step before anything costs money.

[![Validate](https://github.com/yel-hadd/hr-intel/actions/workflows/validate.yml/badge.svg)](https://github.com/yel-hadd/hr-intel/actions/workflows/validate.yml) ![License: MIT](https://img.shields.io/badge/license-MIT-blue)

Walkthrough with real results: [HR Intel: open-source HR skills for Claude on Apify MCP](https://use-apify.com/blog/hr-intel-claude-apify-hr-skills).

> "Benchmark pay for a Senior Data Analyst in Austin and Denver"
>
> → Plans 2 Indeed runs (200 postings, ~$0.02), asks you, runs them, cleans out mismatched titles and returns P10–P90 bands per city with sample sizes and caveats.

## What it does

| Skill | Ask it | Data | Typical cost |
|---|---|---|---|
| **benchmarking-salaries** | "What should we pay a mid-level Product Designer in London?" | Indeed, LinkedIn, Glassdoor postings with posted pay | $0.01–$0.30 |
| **tracking-competitor-hiring** | "What are Ramp and Brex hiring for? What changed since last week?" | Greenhouse, Lever and Ashby boards (free), ATS feed, LinkedIn jobs | free–$0.60 |
| **analyzing-employer-reviews** | "Why do our Glassdoor reviews trail Klaviyo's?" | Indeed and Glassdoor reviews | $0.15–$1 |
| **writing-job-descriptions** | "Write a JD for a Senior Backend Engineer, remote US" | 20 comparable postings from employer career sites | $0.01–$0.25 |
| **sourcing-candidates** | "Map data engineers in Berlin at our 3 competitors, shortlist 25" | Public LinkedIn profiles, optional work emails | $0.30–$1 |
| **setting-up-hr-intel** | "Set up HR Intel" | Saves your company, competitors, locations and spend cap | free |

Real output from these skills is in [examples/](examples/).

### Safe by design

- **You approve every paid run.** Each skill shows the plan, the estimated cost and a hard cap, then asks one question (Claude Code's `AskUserQuestion`, or your agent's equivalent). Nothing runs on a guess.
- **Hard spend caps.** Every Apify run carries `maxTotalChargeUsd`. In Claude Code a hook blocks any run without a cap or above your limit (default $5).
- **Free first.** Public ATS boards are read directly at no cost. Paid Actors are the fallback.
- **Personal data is gated.** Sourcing asks for the purpose, the candidates' region and the retention period once per conversation, adds GDPR notice text for EU/UK, writes a delete-by date, and only drafts outreach. You send it.

## Install

You need an Apify account and Python 3 (for two small helper scripts; preinstalled on macOS and most Linux). The free Apify plan includes $5 of usage a month, enough for dozens of reports. [Create an Apify account](https://apify.com?fpr=use-apify) (affiliate link: it costs you nothing, and the author may earn a commission).

### Claude Code

```
/plugin marketplace add yel-hadd/hr-intel
/plugin install hr-intel@hr-intel
```

Then run `/mcp`, open **plugin:hr-intel:apify** and choose **Authenticate** to sign in to Apify in your browser. Finish with "Set up HR Intel".

To set your spend limit: `/plugin configure hr-intel`.

### Claude Desktop, claude.ai and Cowork

1. **Customize → Plugins → Add marketplace** → `yel-hadd/hr-intel`, then install **HR Intel**.
2. **Customize → Connectors → Discover** → search **Apify** → **Add**, and sign in to Apify (Apify's recommended route; details in [docs/harnesses.md](docs/harnesses.md)).
3. In a chat, enable the Apify connector from the tools menu, and say "Set up HR Intel".

Chat apps run the skills and the connector but not the Claude Code spend hook, so the approval question is your guardrail there. The setup skill gives you a block to paste into your Project instructions so every chat knows your company and competitors.

### Codex, Grok Build, Gemini CLI, Copilot, OpenCode and others

See [docs/harnesses.md](docs/harnesses.md). The short version for any agent that reads Agent Skills:

```bash
npx skills add yel-hadd/hr-intel
```

then connect the Apify MCP server to your agent with OAuth sign-in, using the pinned URL in [docs/harnesses.md](docs/harnesses.md).

### Or let your agent install it

Paste this into Claude Code (or Codex, Gemini CLI and so on):

```text
Install the HR Intel toolkit from https://github.com/yel-hadd/hr-intel for me.
1. Detect which agent you are. If you are Claude Code, run:
   claude plugin install hr-intel --marketplace yel-hadd/hr-intel --scope user
   Otherwise follow docs/harnesses.md in that repository for your agent.
2. Check whether an Apify MCP server is configured. If it is not, add it the way
   docs/harnesses.md describes for your agent, using OAuth sign-in. Never ask me to paste
   an API token into this chat or save it in a project file.
3. Tell me exactly what I must do myself (restart, /mcp → Authenticate, and so on),
   one step per line, then stop and wait for me.
4. When I confirm, use the setting-up-hr-intel skill to set up my profile.
```

In Claude Desktop or claude.ai, paste this instead:

```text
Walk me through installing HR Intel (github.com/yel-hadd/hr-intel): the plugin under
Customize → Plugins (marketplace yel-hadd/hr-intel) and the Apify connector under
Customize → Connectors → Discover. One step at a time; wait for me to confirm each.
Then set up my HR Intel profile.
```

## Tested

- **11 behaviour evals** (`hr-intel/evals/`, run with `claude plugin eval ./hr-intel`) check the guardrails: no paid run before approval, asking for missing inputs, the personal-data check, refusing protected-trait filters, never identifying reviewers, free boards first, and handling a token pasted into chat. With the plugin, Claude Opus 5.5 and Claude Sonnet 5.5 each pass 22 of 22 runs (2 per case). Without it, the same model scores 50–67% on the five spend, privacy and token cases.
- **End-to-end runs** against live Apify data produced the reports in [examples/](examples/). A sourcing run (Berlin data engineers at two competitors) asked the four personal-data questions, then showed a capped plan, then built an aggregate talent map with no names, for about $0.51. Its output isn't published.
- **Models:** Opus and Sonnet follow the approval steps reliably. Haiku sometimes skips the clarifying questions or answers without loading a skill, so use it only for simple lookups.

## Costs

Apify bills your account per result. Prices are pinned per Actor in each skill and listed in [docs/costs.md](docs/costs.md). Most reports cost a few cents and almost all cost under $1; the priciest common task, a 6-segment talent map, is about $0.60. Each skill reports its estimated spend; the exact charge is in Apify Console → Runs.

## Compliance

Job postings and aggregate reviews are low-risk public data. Candidate profiles are personal data: read [docs/COMPLIANCE.md](docs/COMPLIANCE.md) before sourcing, especially in the EU/UK. Scraping LinkedIn may breach LinkedIn's terms of service. HR Intel produces decision support for people: it never sends messages, never screens anyone out and is not legal advice. Privacy: [docs/PRIVACY.md](docs/PRIVACY.md).

## How it works

```
hr-intel/                     the plugin (Claude Code + Codex manifests)
  skills/<skill>/SKILL.md     workflow, approval gate, cost table
  skills/<skill>/reference.md Actor inputs, lean field lists, codebooks
  skills/*/scripts/*.py       deterministic helpers (stdlib Python): ATS fetch + diff, salary stats
  hooks/cap_guard.py          Claude Code PreToolUse hook: blocks uncapped or over-limit runs
  .mcp.json                   Apify MCP server: OAuth, tools pinned as Apify recommends
.claude-plugin/marketplace.json   Claude marketplace
.agents/plugins/marketplace.json  Codex marketplace
```

Skills call Apify through three MCP tools: `call-actor` with a spend cap, `get-actor-run` to wait, and `get-dataset-items` with a short `fields` list. That list matters: an Indeed posting is about 19,000 characters in full and about 370 with the list, so reading 100 postings takes roughly 9k tokens instead of 475k.

## Contributing

Issues and pull requests are welcome, especially new pinned Actors, countries and eval cases. See [AGENTS.md](AGENTS.md) for the repo rules (lint, gate block, evals).

MIT © Yassine El Haddad. Not affiliated with Apify, Anthropic, LinkedIn, Indeed or Glassdoor.
