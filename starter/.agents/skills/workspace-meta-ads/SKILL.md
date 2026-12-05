---
name: workspace-meta-ads
description: "Draft Facebook and Instagram ad experiments (variants, audiences, measurement) without touching a live account. Use when planning or refreshing Meta ads creative or tests."
license: MIT
metadata:
  author: AI Evolution Polska and contributors
  source: https://github.com/aievolutionpl/agent-workspace
---

# Meta Ads drafting

**Inputs:** Objective, audience, offer, landing page, approved claims, budget ceiling if provided, and asset rights.

Write a control and two hypotheses. Change only one meaningful variable per comparison, label placement and crop needs, and document the primary event, guardrails, evaluation window and stop decision. Prepare copy and a creative spec. If a visual asset is requested, hand the approved message and test variable to workspace-ad-creative. Review actual renders with workspace-visual-qa. For copy-only planning, do not fabricate visual assets or visual QA. A pinned Meta Ads Designer is available in the catalog for optional reviewed use; no automatic installation or model spend.

**Client context:** if `projects/<client>/brain/output/AGENT_CONTEXT.md` exists, read it first and use only claims from `approved_claims.json` in anything public; target the documented audience pains and follow `creative_brief.md`. No brain yet for a real business? Run `workspace-company-brain` first.

**Pre-flight:** Check offer, CTA and landing-page consistency; test event mapping only in an authorized test environment. Do not connect accounts, launch or change budgets from this skill.

Read the [worked example](references/example.md) when running this workflow for the first time.
