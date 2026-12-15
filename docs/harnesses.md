# Installing HR Intel in your agent

HR Intel is two things: **six Agent Skills** (plain `SKILL.md` folders under `hr-intel/skills/`) and the **Apify MCP server**. Any agent that reads Agent Skills and connects to remote MCP servers can run it.

The setup follows [Apify's MCP documentation](https://docs.apify.com/platform/integrations/mcp):

- **Sign in with OAuth.** Apify recommends Streamable HTTP with OAuth. You sign in to Apify in the browser, and no token goes into any config file.
- **Pin the tools.** For production, Apify recommends listing tools explicitly instead of relying on the defaults. HR Intel uses this URL everywhere:

  ```
  https://mcp.apify.com/?tools=search-actors,fetch-actor-details,call-actor,get-actor-run,get-dataset-items,abort-actor-run
  ```

  Add `&telemetry-enabled=false` if you want to opt out of Apify's MCP telemetry.

| Agent | Skills | Apify server | Approval questions | Spend hook |
|---|---|---|---|---|
| Claude Code | plugin | plugin, OAuth | `AskUserQuestion` | yes |
| Claude Desktop, claude.ai, Cowork | plugin | connector, OAuth | built-in | no |
| Codex | plugin | plugin, OAuth | `request_user_input` in Plan mode, otherwise a numbered list | no |
| Gemini CLI | `npx skills` | extension, OAuth | `ask_user` | no |
| VS Code (Copilot), Grok Build, OpenCode, others | `npx skills` | your agent's MCP config, OAuth | your agent's question tool or a numbered list | no |

Where there is no spend hook, two things guard your spend: the approval question, and the `maxTotalChargeUsd` and `maxItems` caps on every run. Skills never start a paid run without your yes.

## Claude Code

```
/plugin marketplace add yel-hadd/hr-intel
/plugin install hr-intel@hr-intel
```

or from a shell: `claude plugin install hr-intel --marketplace yel-hadd/hr-intel --scope user`.

Then run `/mcp`, choose **plugin:hr-intel:apify**, then **Authenticate**, and sign in to Apify in the browser. Change the per-run limit with `/plugin configure hr-intel` (default $5).

## Claude Desktop, claude.ai and Cowork

1. Customize → Plugins → **Add marketplace** → `yel-hadd/hr-intel` → install **HR Intel**.
2. Connect Apify, as Apify recommends: Customize → Connectors → **Discover** → search **Apify** → **Add**, then sign in. Or add a custom connector (Customize → Connectors → **Add custom connector**) with the pinned URL above.
3. In a chat, turn the connector on in the tools menu and say "Set up HR Intel".

Plugins installed with the Claude Code CLI don't sync to the desktop or web apps, so install them there separately. On Team and Enterprise plans, only an Owner can add a custom connector, and it applies to the whole organization.

## Codex

```bash
codex plugin marketplace add yel-hadd/hr-intel
codex plugin add hr-intel@hr-intel
codex mcp login apify
```

The plugin brings the skills and the `apify` server. `codex mcp login apify` signs you in through the browser.

## Gemini CLI

```bash
npx skills add yel-hadd/hr-intel -a gemini-cli
gemini extensions install https://github.com/yel-hadd/hr-intel
```

The first command installs the skills, and the extension adds the Apify server. Sign in with `/mcp auth apify` inside Gemini CLI.

## Other agents (VS Code with Copilot, Grok Build, OpenCode and so on)

Install the skills with the [skills CLI](https://github.com/vercel-labs/skills):

```bash
npx skills add yel-hadd/hr-intel            # pick your agent when asked
npx skills add yel-hadd/hr-intel -a opencode # or name it
```

Then connect Apify:

**VS Code with GitHub Copilot.** Apify recommends its **apify** agent plugin from the Awesome Copilot marketplace (set `chat.plugins.enabled` to `true`). To configure it by hand instead, use `.vscode/mcp.json`:

```json
{"servers": {"apify": {"type": "http", "url": "https://mcp.apify.com/?tools=search-actors,fetch-actor-details,call-actor,get-actor-run,get-dataset-items,abort-actor-run"}}}
```

**OpenCode** (`opencode.json`), then run `opencode mcp auth apify`:

```json
{"mcp": {"apify": {"type": "remote", "url": "https://mcp.apify.com/?tools=search-actors,fetch-actor-details,call-actor,get-actor-run,get-dataset-items,abort-actor-run"}}}
```

**Any client that supports remote servers with OAuth** (Grok Build's `.cursor/mcp.json` and others) can use Apify's generic config:

```json
{"mcpServers": {"apify": {"url": "https://mcp.apify.com/?tools=search-actors,fetch-actor-details,call-actor,get-actor-run,get-dataset-items,abort-actor-run"}}}
```

**Clients that only run local (stdio) servers:** `npx mcp-remote <pinned URL>`, as in Apify's README.

Apify's CLI can also write the config for Grok Build, VS Code, Codex, Kiro and Antigravity: `apify mcp install <client>`. It writes your API token into that client's config file, so prefer the OAuth configs above, and never run it inside a repository.

## Headless runs and CI (no browser)

OAuth needs a browser. Without one, Apify's documented alternative is an `Authorization: Bearer` header. Keep the token out of the repository and out of chats:

1. Create a dedicated token in [Apify Console → Settings → API & Integrations](https://console.apify.com/settings/integrations), so you can revoke it on its own. Apify shows it only once.
2. Store it as a CI secret or in your machine's secret store, and expose it to the agent as the environment variable `APIFY_TOKEN`.
3. Point the agent at a config that only references the variable. For Claude Code, `claude --mcp-config apify-ci.json`:

   ```json
   {"mcpServers": {"apify": {"type": "http", "url": "https://mcp.apify.com/?tools=search-actors,fetch-actor-details,call-actor,get-actor-run,get-dataset-items,abort-actor-run", "headers": {"Authorization": "Bearer ${APIFY_TOKEN}"}}}}
   ```

   The file holds `${APIFY_TOKEN}`, never the value, so it is safe to commit.

If a token ever ends up in a chat, a commit or a shared file, revoke it in Apify Console right away and create a new one.

## Check it works

Ask "Set up HR Intel". The setup skill checks the Apify connection with a free call, then saves your profile.

## Scripts

Two skills call stdlib Python 3 scripts: `ats_jobs.py` (competitor boards) and `salary_stats.py` (percentiles). Agents without a shell, such as the chat apps, fetch the same public endpoints with web fetch. They compute the statistics with code execution, or by hand if they must, and say so in the report.
