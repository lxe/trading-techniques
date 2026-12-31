# Price-path curvature versus extreme daily gains

**Lead W099A**

Two stocks can finish a quarter with the same return while one earns almost everything in a late surge. A curvature screen asks whether those late gains predict reversal beyond the information in the largest individual jumps.

## Proposed rule

For each of the hundred large stocks selected by dollar volume at the time, cumulate 90 sessions of market-adjusted returns. Subtract the average height of that path from the midpoint of its first and last values. A late surge generally leaves the path below the straight line between the endpoints and gives a positive score. Exclude the top fifth before selecting trend leaders.

## Comparison

Compare adding the exclusion with replacing the existing screen on the five largest residual gains. Track the number of eligible stocks. A quadratic coefficient and a soft rank penalty were proposed alternatives, with no separate results here.

## Recorded result

Both versions reduced portfolio Sharpe in development at double costs and during the earlier stress period. Replacing the jump screen did more damage than adding the curvature exclusion in development.

## Research value

2 + 2 + 2 + 1 — The replacement test compares the two signals directly. The added exclusion also changes the size of an already limited candidate pool.

Reproducibility 1/2 — Changes in development Sharpe at double costs show the same ordering under two exposure assumptions. The individual stock paths are unavailable.

| Curvature screen | Cash | 1.4× margin |
| --- | --- | --- |
| Added | −0.034 | −0.039 |
| Replaced jump screen | −0.046 | −0.051 |

## Related techniques

- [Removing assets and shifting rebalance days](../techniques/validation/universe-ablations.md)

## Related leads

- [Excluding stocks with the largest residual daily gains](excluding-stocks-with-the-largest-residual-daily-gains.md)
- [Concentration of a stock trend in its final month](concentration-of-a-stock-trend-in-its-final-month.md)

## Sources

- Price-Path Convexity and Short-Horizon Return Predictability · `src-fab7a258bb4f`
