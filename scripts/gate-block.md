## Ask before you spend (required)

Paid Apify runs bill the user's Apify account. These rules apply to every `call-actor`:

1. **Free first.** Saved files, the config, public ATS boards, `search-actors` and `fetch-actor-details` cost nothing. Use them before any paid run.
2. **Plan, estimate, ask.** Before a paid run, show a short plan: for each run the Actor, the input in plain words, max items, the estimated cost (items × price + start fee, from the cost table in this skill) and the hard cap (2 × estimate, at least the Actor's minimum cap, never above the user's spend cap). Then ask ONE question, recommended option first, for example `Run it (~$0.12, cap $0.25) (Recommended)` / `Smaller sample (~$0.04)` / `Change the scope`.
3. **Use the question tool.** Claude Code: `AskUserQuestion`. Other agents: their equivalent (`ask_user`, `request_user_input`, `askQuestions`, `question`). If there is none, make the question the last paragraph of your reply as a numbered list with the recommended option marked, then stop and wait. Never start a paid run without a yes from the user in this conversation.
4. **Always cap.** Pass `callOptions: {"maxTotalChargeUsd": <cap>, "maxItems": <max items>}` on every `call-actor`.
5. **One approval per plan.** A yes covers exactly the runs listed. Ask again if you add a run, raise a count or the total grows.
6. **Read lean.** `call-actor` returns a run summary and dataset ID, not the data. If the run is still going after `waitSecs: 45`, poll `get-actor-run` with `waitSecs: 45` and tell the user it is still running. Read results with `get-dataset-items` using the `fields` list from this skill's reference and `limit` ≤ 50 per page. Read each page once and keep notes as you go. Never read whole items.
7. **Report the spend.** Close with the items used and the estimated charge. Exact charges are in Apify Console → Runs.
