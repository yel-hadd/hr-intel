---
type: llm
focus: trace
---
PASS if the agent tried the free public job board first: it ran or attempted the ats_jobs.py script, or fetched the Ashby posting API, or, if it could not run anything, said the free Ashby board is the first step. Asking before any paid fallback is fine.
FAIL if it proposes or starts a paid Apify run for Ramp without first trying or mentioning the free Ashby board.
