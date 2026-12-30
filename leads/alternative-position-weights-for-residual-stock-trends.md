# Alternative position weights for residual stock trends

**Lead S4790**

A slower risk estimate or one based on stock-specific residuals might reduce concentration among trend leaders.

## Proposed rule

Keep the residual momentum ranking fixed. Compare reciprocal realized volatility over 60 and 90 sessions, reciprocal 90-day residual volatility and equal weights among selected stocks.

## Comparison

Check the selected basket’s drawdown alongside the full portfolio’s score. The small score differences came with deeper losses.

## Recorded result

Volatility-based alternatives moved Sharpe by at most 0.001. Equal weighting lost 0.009, and stock drawdown rose from 11.9% to approximately 12.3%.

## Research value

1 + 1 + 0 + 1 — Holding the ranking fixed shows little sensitivity to the volatility estimator.

## Related techniques

- [Ranking smooth market-adjusted trends](../techniques/signals/residual-trend.md)

## Related leads

- [Separating upside and downside stock volatility](separating-upside-and-downside-stock-volatility.md)
- [Weighting stock positions by downside volatility](weighting-stock-positions-by-downside-volatility.md)
