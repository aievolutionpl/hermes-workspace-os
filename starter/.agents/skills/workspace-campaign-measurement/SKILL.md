---
name: workspace-campaign-measurement
description: "Compare campaign results and identify the next measurement decision. Use when reviewing channel performance, conversion rates, acquisition cost, or campaign tracking."
license: MIT
metadata:
  author: AI Evolution Polska and contributors
  source: https://github.com/aievolutionpl/agent-workspace
---

# Campaign measurement

Start with the decision the reader needs to make, such as whether to repeat a campaign or repair its tracking. Use the brief and available aggregate exports. Record the date range, time zone, currency, conversion definition and attribution window where relevant.

1. Match each channel to its source and unit. Platform clicks, analytics sessions and CRM leads count different things. If the goal is qualified leads, use deduplicated qualified leads as the outcome and describe any attribution gap.
2. Keep the underlying counts beside each rate. Calculate cost per outcome as total spend divided by total outcomes. Calculate a combined rate from summed counts with the same definition. A zero denominator or missing field gives an unavailable metric.
3. Compare equivalent periods or groups and identify material differences in spend, attribution or sample size. Describe observed changes. Reserve causal claims for a test that can support them.
4. Return a short decision note with the metric table, its source, the main uncertainty and one next check. For a tagging gap, specify consistent `utm_source`, `utm_medium` and `utm_campaign` on external campaign links. Use `utm_content` when variants need distinguishing.

Before handing off, recalculate the headline metric from the totals and confirm that the recommendation answers the original decision. Keep any budget change as a proposal unless execution is in scope.

See the [worked example](references/example.md) for a fictional decision and its evidence.
