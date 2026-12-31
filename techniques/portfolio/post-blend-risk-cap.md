# Applying exposure limits after all portfolio adjustments

A crisis limit on long equity applies to the portfolio that reaches the order planner. Adding a seasonal basket after the limit check can breach it even when every component passed its own checks.

## Measuring the final target

Merge all contributions into one weight per instrument. Classify each instrument once and reject missing classifications. For a long exposure limit, add the positive parts of the merged weights in each group. Keep hedge credits separate unless the policy explicitly grants them.

For a group with exposure E above limit C, multiply its positive weights by C/E and send the difference to an eligible reserve outside the group. Recheck every limit after rounding and capital scaling. Avoid renormalizing the reduced portfolio back to its old risky weight. If a later transformation changes risk, repeat the check at that boundary.

Suppose the core reaches its 25% ceiling and another rule moves 9.875% out of cash into stocks. The combined 34.875% needs a factor of 25/34.875, about 0.717. Reducing the core alone would require a different rule that first reserves the whole seasonal allocation.

## Separating a bad target from delayed execution

Inject a price shock while the seasonal rule is active. Save exposures before the overlay, after combining, at order submission and after fills. Run at two capital multipliers and with the overlay disabled. A compliant target alongside excess holdings calls for fill and restriction analysis. An excessive target before any orders identifies a construction error.

## Research value

2 + 3 + 1 + 1 — An individually compliant overlay can invalidate a crisis limit when the portfolio is assembled in the wrong order.

Reproducibility 1/2 — Compare the recorded counts across two historical intervals with the corrected total.

## Project evidence

- [Seventy days over the equity limit after seasonal allocations](../../cases/study-post-blend-risk-cap.md)

## Related techniques

- [Giving protective reductions priority over turnover rules](../execution/risk-cuts.md)
- [Reserving crisis capacity for unsellable shares and working buys](../execution/locked-budget-reallocation.md)
- [Tracing repeated use of a risk multiplier](../portfolio/risk-stacking.md)
