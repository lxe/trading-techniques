# Excluding stocks with the largest residual daily gains

**Lead L230**

A trend portfolio can mistake a few exceptional company-specific jumps for persistent appreciation.

## Proposed rule

For each stock average its five largest recent daily returns after removing the common market component. Exclude scores above the 80th percentile before selecting trend leaders. Freeze the estimation window and market model before comparing variants.

## Comparison

Repeat with raw gains, with realized volatility instead of jumps, with the exclusion reversed and with no exclusion. Compare portfolio growth separately from Sharpe.

## Recorded result

The residual screen beat raw gains by 0.004 to 0.022 Sharpe in all twelve development comparisons. Removing the screen added 0.60 to 0.89 percentage points of annual growth but cost 0.030 to 0.039 Sharpe at double costs. In 2025–2026 the screen beat the reversed exclusion by 0.165 Sharpe. That last comparison does not establish superiority to raw gains in the later sample.

## Research value

2 + 3 + 2 + 1 — Separating common rallies from individual jumps changes the ranking, while removing the screen altogether changes the growth tradeoff.

## Related techniques

- [Ranking smooth market-adjusted trends](../techniques/signals/residual-trend.md)

## Related leads

- [Excluding recent extreme gainers from new stock purchases](excluding-recent-extreme-gainers-from-new-stock-purchases.md)
- [Continuation after a fund’s largest daily gain](continuation-after-a-fund-s-largest-daily-gain.md)
