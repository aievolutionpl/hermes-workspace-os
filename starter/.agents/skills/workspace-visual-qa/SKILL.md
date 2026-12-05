---
name: workspace-visual-qa
description: "Review actual visual outputs for readability, accuracy, brand fit, layout and accessibility. Use before approving generated graphics, ad assets or screenshots."
license: MIT
metadata:
  author: AI Evolution Polska and contributors
  source: https://github.com/aievolutionpl/agent-workspace
---

# Visual QA

**Inputs:** rendered artifact or screenshot, brief, target dimensions, brand references and exact text.

1. Inspect the actual artifact at the intended size, including a mobile preview if relevant. If you cannot view it, record blocked; never pass visual QA based on a filename or prompt.
2. Check identity and object consistency; inspect hierarchy, contrast, typography, alignment, spacing, cropping, safe areas, missing elements and artifacts.
3. Compare visible claims, numbers, spelling and logos against source copy. Check accessibility for the format; for UI consider keyboard focus, responsive layout and reduced motion.
4. Record blocker, major and minor findings with location and a specific fix. Iterate the smallest necessary change if authorized, then inspect again. Distinguish visible findings from untested technical properties.
5. Record verdict and evidence pointer. If a blocker or required unverified check remains, do not mark complete.

No fabricated inspection or automatic publication. A design score is a rubric judgment, not a measured audience outcome.

Read the [worked example](references/example.md) when running this workflow for the first time.
