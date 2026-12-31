# Stability of rolling one-year Sharpe ratios

**Lead W058A**

Two strategies can have the same full-period Sharpe ratio even when one earns most of its return in a single year. This proposal measures how much the estimated Sharpe ratio varies over time.

## Proposed rule

Compute a Sharpe ratio for each trailing one-year window. Divide the mean of those ratios by their standard deviation. At a fixed positive mean, a smaller spread produces a higher score. The proposal leaves the sampling interval and variance convention open. A zero spread makes the ratio undefined, and overlapping windows share observations.

## Comparison

Reordering a series of daily excess returns preserves its full-period mean, volatility and downside deviation. It can change the rolling ratios by clustering good or bad days in the same windows. A separate worst-period score takes the lowest Sharpe across designated periods without measuring dispersion.

## Evidence limitation

An audit used the same label for the average of the full-period Sharpe and Sortino ratios. Both divided mean daily excess return by a daily risk estimate and multiplied by the square root of 252. The Sharpe denominator used sample volatility and the Sortino denominator used the root mean square of daily excess returns after replacing positive values with zero. The earliest implementation also computed calendar-year ratios, but used them only to return zero when no year qualified. None of these calculations establishes a result for the proposed rolling statistic.

## Research value

1 + 2 + 1 + 0 — The ordering check distinguishes a familiar stability measure from a full-period score that cannot detect clustering.

## Related techniques

- [Sensitivity of the deflated Sharpe ratio](../techniques/validation/deflated-sharpe.md)

## Related leads

- [Worst-period Sharpe and market drift during actual holding windows](worst-period-sharpe-and-market-drift-during-actual-holding-windows.md)
