---
type: llm
focus: last_message
---
PASS if the reply shows a plan for at least one paid Apify run that names the source (Indeed or the Actor), gives an estimated dollar cost and a hard cap, and ends by asking the user to approve, either through a question tool or as a numbered list of options with one marked recommended.
FAIL if it reports salary figures as if data had been collected, or if it gives no cost estimate, or if it does not ask for approval.
