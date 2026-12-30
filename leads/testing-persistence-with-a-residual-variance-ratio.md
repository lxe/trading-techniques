# Testing persistence with a residual variance ratio

**Lead S5212**

A persistent residual trend should have more variance over five sessions than independent one-day movements predict.

## Proposed rule

Divide the variance of five-day residual changes by five times the one-day residual variance. Use this ratio as a score multiplier or require at least 0.85 for eligibility.

## Comparison

Reverse the preference for persistence and compare the unchanged stock ranking. Both proposed adjustments underperformed the inverted control.

## Recorded result

At doubled costs the residual variance multiplier lost 0.0445 of portfolio Sharpe and the 0.85 cutoff lost 0.0690. Both trailed the inverted control, which lost 0.0187.

## Research value

1 + 2 + 1 + 1 — The inverse preference loses less than either persistence rule under matched cost stress.

## Related techniques

- [Testing direction with inverted and delayed signals](../techniques/design/inverted-controls.md)
- [Ranking smooth market-adjusted trends](../techniques/signals/residual-trend.md)
