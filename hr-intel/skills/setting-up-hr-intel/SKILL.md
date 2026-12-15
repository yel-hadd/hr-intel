---
name: setting-up-hr-intel
description: Sets up and checks the HR Intel toolkit. Verifies the Apify MCP connection and sign-in, then records the company, competitors, hiring locations and per-run spend cap in hr-intel.config.md so other HR Intel skills never re-ask. Use on first use, when Apify tools are missing or not signed in, or when the user wants to change competitors, locations, currency or spending limits.
license: MIT
metadata:
  author: Yassine El Haddad
  version: 0.1.3
---

# Setting up HR Intel

Goal: in under five minutes, the user has a working Apify connection and a saved profile, and knows what to ask next. Keep the tone friendly and brief. This skill spends nothing.

**First, check the user's message for a pasted secret** (for example `apify_api_...`). If there is one, open your reply with: it is now exposed, so revoke it in Apify Console → Settings → API & Integrations and create a new one; it belongs in the agent's settings or environment, never in chat. Do not use, store or repeat it. Then continue, and repeat this warning in your final reply of the turn: a note written between tool calls may not be shown.

**If the user asks where an API token should go, answer that first, even when Apify is already connected:** not in the chat and not in a project file that could be committed. Use browser sign-in (OAuth); where a token is unavoidable, put it in the agent's own settings or an environment variable set outside the project. Put this answer in your final reply of the turn, then continue with setup.

## Step 1: Check the Apify connection

Look at your available tools for the Apify MCP server (`search-actors`, `call-actor`, `get-dataset-items`).

- **No Apify tools at all** → the server is not connected. Give the user the matching fix from the table below, then stop and wait.
- **`search-actors` exists but `call-actor` does not** → connected but not signed in. Same table.
- **`call-actor` exists** → signed in. Run one free check: `search-actors` with keywords `indeed jobs` and limit 1. If it answers, say "Apify is connected" and continue.

| Where the user is | Fix |
|---|---|
| Claude Code | Run `/mcp`, open `plugin:hr-intel:apify`, choose **Enable** if shown, then **Authenticate** and sign in to Apify in the browser. A free Apify account works (it includes $5 of monthly usage). |
| Claude Desktop / claude.ai | Customize → Connectors → **Discover** → search **Apify** → **Add**, and sign in to Apify. Then enable the connector in the chat's tools menu. |
| Codex | Run `codex mcp login apify` and sign in in the browser. |
| Other agents | Follow `docs/harnesses.md` in the hr-intel repository. |

Never ask the user to paste an API token into the chat or to save it in a project file. Prefer browser sign-in; where a token is unavoidable it goes into the agent's own settings or an environment variable set outside the project, never into the conversation or the repository.

## Step 2: Load or create the profile

If `hr-intel.config.md` exists in the working folder, read it, show a 5-line summary, and ask whether anything changed. Otherwise collect it in two short rounds.

**Round 1 (free text, one message).** Ask the user to reply with:
1. Company name and careers page URL
2. Up to 5 competitors for talent (name + careers page URL if known)
3. Main hiring locations (city, country)

End your turn after asking. Do not guess these.

**Round 2 (choices).** Ask these in ONE structured question call (Claude Code: `AskUserQuestion`; other agents: their question tool; if none, a numbered list as the last paragraph, then stop):

| Header | Question | Options (recommended first) |
|---|---|---|
| Spend cap | Maximum Apify spend per run? | `$2 per run (Recommended)`, `$5 per run`, `$0.50 per run` |
| Currency | Report salaries in? | the local currency of their first location (Recommended), `USD`, `EUR` |
| Privacy | Where are the candidates you may source? | `EU/UK (GDPR applies)`, `US only`, `Mixed / global` |
| Reports | Where should reports go? | `Save files in this folder (Recommended)`, `Show in chat only` |

## Step 3: Save the profile

Write `hr-intel.config.md` in the working folder using the template in [config-template.md](config-template.md). Never write a token or any other secret into it, or into any other project file. In chat-only apps (claude.ai, Claude Desktop chat) there is no folder: show the filled template in a code block and tell the user to paste it into the Project instructions (Project → Instructions), so every chat in that project starts with it.

If the cap the user picked is above the Claude Code guard limit (default $5), tell them to raise it with `/plugin configure hr-intel`.

## Step 4: Hand off

Finish with what they can ask now, tailored to their profile, for example:

- "Benchmark pay for a Senior Data Analyst in Austin and Denver"
- "What are [competitor 1] and [competitor 2] hiring for right now?"
- "Compare our Glassdoor reviews with [competitor 1]"
- "Write a job description for a Product Designer, grounded in the market"
- "Find 20 senior backend engineers in Berlin who work at [competitor 1]"

Add one line: every paid step is shown with its estimated cost and runs only after they say yes.
