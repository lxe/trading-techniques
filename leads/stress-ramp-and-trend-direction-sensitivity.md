# Stress ramp and trend direction sensitivity

**Lead L060**

A defensive allocation should remain useful across neighboring ramp settings and different treatments of weak trends.

## Proposed rule

Map mean stress percentile p to equity fraction (upper threshold minus p) divided by width, bounded from zero to one. Cross upper thresholds 0.80, 0.85 and 0.90 with widths 0.20, 0.25, 0.30 and 0.40.

## Comparison

Compare positive-only and signed trend votes on identical daily portfolios, then add intraday activity with one or two basis points of cost and a one-minute delay.

## Recorded result

A follow-up comparison reported that smoothing the stress transition added 0.078 to the Sharpe ratio and eliminated 751 orders. That comparison alone does not establish that all neighboring widths performed similarly.

## Research value

1 + 2 + 1 + 1 — A smoother stress transition removed 751 orders, though the result does not establish a stable range of ramp widths.

## Related techniques

- [Testing a neighborhood around a cutoff](../techniques/validation/threshold-neighborhood.md)

## Related leads

- [Portfolio volatility and graded stress votes](portfolio-volatility-and-graded-stress-votes.md)
- [Gradual exposure cuts as stress rises](gradual-exposure-cuts-as-stress-rises.md)
