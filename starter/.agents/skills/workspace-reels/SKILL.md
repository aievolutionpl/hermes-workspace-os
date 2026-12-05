---
name: workspace-reels
description: "Plan 9:16 reels, TikToks or Shorts: hook, timed script, shot list, captions and export checks. Use when the deliverable is a short vertical video or its edit packet."
license: MIT
metadata:
  author: AI Evolution Polska and contributors
  source: https://github.com/aievolutionpl/agent-workspace
---

# Short-form reels

**Inputs:** One viewer outcome, approved footage, language, platform and desired length.

Write the first visual beat, script, shot list and timestamps. Design for 9:16 unless brief requires another ratio. Attach subtitle text and a cover line. If rendering is authorized and tooling exists, export a preview; otherwise deliver the edit packet.

**Client context:** if `projects/<client>/brain/output/AGENT_CONTEXT.md` exists, read it first and use only claims from `approved_claims.json` in anything public; take hooks from `CONTENT_PLAYBOOK.md` and caption colours from `brand_tokens.json`. No brain yet for a real business? Run `workspace-company-brain` first.

**Pre-flight:** Mobile preview: keep captions clear of interface overlays, proofread names and accents, check voice intelligibility and verify duration on the exported file.

Read the [worked example](references/example.md) when running this workflow for the first time.
