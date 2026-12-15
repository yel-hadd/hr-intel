# Working on HR Intel

Rules for anyone, human or agent, changing this repository.

## Layout
- `hr-intel/` is the plugin. Claude Code reads `.claude-plugin/plugin.json`, Codex reads `.codex-plugin/plugin.json`; both share `skills/`, `.mcp.json` and `assets/`.
- `.claude-plugin/marketplace.json` and `.agents/plugins/marketplace.json` at the root are the Claude and Codex marketplaces.
- `scripts/gate-block.md` is the single source of the "Ask before you spend" block. Edit it there, then run `python3 scripts/sync_gate.py`. Never edit the block inside a SKILL.md.

## Skill rules
- Frontmatter keys: `name`, `description`, `license`, `metadata` only (anything else breaks claude.ai uploads). `name` equals the folder name.
- Description: third person, what it does and "Use when ...", under 1024 characters.
- SKILL.md under 500 lines; details go in `reference.md`, one level deep.
- Every paid Actor gets a row in the skill's cost table and in `docs/costs.md`, with a price checked against the Apify Store and a minimum cap.
- Every `fields` list must be tested against a real dataset. Dotted paths into lists return nothing.
- Personal data: collect the minimum, never photos, pronouns, phones or personal emails. Outreach is drafted, never sent.

## Checks (CI runs all of them)
```bash
python3 scripts/lint_skills.py
python3 hr-intel/hooks/cap_guard.py --self-test
python3 hr-intel/skills/benchmarking-salaries/scripts/salary_stats.py --self-test
python3 hr-intel/skills/tracking-competitor-hiring/scripts/ats_jobs.py --self-test
claude plugin validate --strict ./hr-intel && claude plugin validate --strict .
```
Behaviour evals live in `hr-intel/evals/` and run with `claude plugin eval ./hr-intel` (they use model tokens; run them before a release, not on every commit).

## Never commit
`hr-intel-data/`, `hr-intel-reports/`, `hr-intel.config.md`, API tokens, or real candidate data. Examples in `examples/` must be aggregate or anonymised.
