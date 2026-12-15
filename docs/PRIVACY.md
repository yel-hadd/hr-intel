# Privacy

HR Intel is a set of instructions and two small local scripts. It has no server, collects no telemetry and sends nothing to its author.

**Where your data goes when you use it:**

- **Your AI agent** (Claude, Codex and so on) reads your prompts, the data it fetches and the reports it writes, under that provider's terms.
- **Apify** runs the Actors you approve, under your Apify account and [Apify's privacy policy](https://apify.com/privacy-policy). Run inputs and results stay in your Apify storage until its retention period ends or you delete them.
- **Public job boards** (Greenhouse, Lever, Ashby) receive ordinary unauthenticated API requests from your machine when you track competitors.
- **Your working folder** holds the saved profile, data snapshots and reports. Nothing leaves it unless you share it.

The MCP server URL lists the six Apify tools the skills use (`?tools=...`), as Apify recommends for production. Apify collects its own MCP telemetry by default; add `&telemetry-enabled=false` to the URL to opt out.

Questions or concerns: open an issue at https://github.com/yel-hadd/hr-intel/issues.
