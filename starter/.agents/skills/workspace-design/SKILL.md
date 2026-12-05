---
name: workspace-design
description: "Turn a product or content brief into a visual spec and a reviewable design direction. Use before building a page, app screen, ad visual or any asset judged by how it looks."
license: MIT
metadata:
  author: AI Evolution Polska and contributors
  source: https://github.com/aievolutionpl/agent-workspace
---

# Design direction

**Inputs:** Audience, task, brand assets, surfaces and accessibility requirements.

Make two materially different visual directions, then choose one against the user goal. Specify hierarchy, type scale, spacing, contrast, responsive behavior and imagery. Produce a design spec or preview, not an unreviewed production change.

**Client context:** if `projects/<client>/brain/output/AGENT_CONTEXT.md` exists, read it first and use only claims from `approved_claims.json` in anything public; use `brand_tokens.css` and the approved logo instead of inventing a palette. No brain yet for a real business? Run `workspace-company-brain` first.

**Pre-flight:** Inspect narrow and wide layouts, keyboard focus and contrast where applicable; label any checks that need a rendered preview.

Read the [worked example](references/example.md) when running this workflow for the first time.
