# Worked example: Company brain

A fictional bakery, Northgate Loaf, wants three Instagram posts. No brain exists yet and the CLI is not installed.

1. Manual mode: the agent drafts `projects/northgate-loaf/brain/output/AGENT_CONTEXT.md` from the brief and creates an empty `output/approved_claims.json` (`[]`). The website says "best sourdough in town" and "open since 1998". Both go under Open questions, not Approved claims, because only the owner can confirm them.
2. The owner confirms "open since 1998" (invoice archive) and rejects "best in town". The agent adds the first to `approved_claims.json` with its source and date, and deletes the second from Open questions.
3. `memory/FACTS.md` gets one pointer line to the brain. The posts may say "baking since 1998". They may not say "best in town".
4. Verification records the claim check in `evidence/BAKE-1/verify.md`: every factual sentence in the three captions maps to an approved claim.
