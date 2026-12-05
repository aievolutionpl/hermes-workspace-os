---
name: workspace-marketing
description: "Plan a focused campaign: positioning, message map, channel copy and success measures. Use when the task is a launch, offer, campaign or content plan for a brand."
license: MIT
metadata:
  author: AI Evolution Polska and contributors
  source: https://github.com/aievolutionpl/agent-workspace
---

# Marketing plan

**Inputs:** Offer, audience, proof, CTA, owned channels and one business outcome.

Write a message map: audience friction → specific promise → proof → CTA. Create a small content plan with distinct hooks and map each piece to a channel and funnel stage. Separate draft, approval and publication.

**Client context:** if `projects/<client>/brain/output/AGENT_CONTEXT.md` exists, read it first and use only claims from `approved_claims.json` in anything public; pull pillars and hooks from `CONTENT_PLAYBOOK.md`. No brain yet for a real business? Run `workspace-company-brain` first.

**Pre-flight:** Verify every factual claim against a source. Use a primary metric and a guardrail; leave baseline unknown unless measured.

Read the [worked example](references/example.md) when running this workflow for the first time.
