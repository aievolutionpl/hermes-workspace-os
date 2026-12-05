---
name: workspace-seo
description: "Audit search visibility and turn evidence into a prioritized fix backlog. Use for rankings, traffic drops, technical SEO, on-page issues or AI-search visibility."
license: MIT
metadata:
  author: AI Evolution Polska and contributors
  source: https://github.com/aievolutionpl/agent-workspace
---

# SEO and search discovery

**Inputs:** In-scope URLs, audience intent and any authorized Search Console or analytics export.

Sample representative pages. Separate crawlability, indexation, on-page relevance and internal linking. Record URL, evidence, impact, suggested fix and validation. For AI discovery, improve answer clarity and attributable sources; never promise citations or rankings.

**Client context:** if `projects/<client>/brain/output/AGENT_CONTEXT.md` exists, read it first and use only claims from `approved_claims.json` in anything public; seed keywords from `CONTENT_PLAYBOOK.md` and compare against `COMPETITORS.md`. No brain yet for a real business? Run `workspace-company-brain` first.

**Pre-flight:** Distinguish source HTML, rendered DOM and verified indexing. Missing data is unknown. Pick a before/after observation for the top fix.

Read the [worked example](references/example.md) when running this workflow for the first time.
