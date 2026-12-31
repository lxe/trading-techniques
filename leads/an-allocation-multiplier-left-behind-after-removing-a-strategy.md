# An allocation multiplier left behind after removing a strategy

**Lead W100A**

An apparently obsolete multiplier may now set the effective risk budget for the surviving strategy. Deleting it can increase exposure even if the positions and signals do not change.

## Proposed rule

Start with a volatility target of 12%. Scale the target by 0.75 and then 0.85, leaving 7.65% before other constraints. Change only the first multiplier to 0.80, 0.85, 0.90 or 1.00. Track the resulting weights after portfolio limits and any reserve allocation.

## Comparison

Compare growth, drawdown and Sharpe at the same costs. Measure actual reserve use before concluding that the removed component left capital idle. A lower volatility target need not translate into the same fraction of cash every day.

## Recorded result

Increasing the multiplier raised annual growth by 0.16 to 1.02 percentage points. Sharpe declined as the multiplier rose in all four configurations. Drawdowns deepened by 2 to 48 basis points in development and by 17 to 96 basis points during earlier stress at double costs.

## Research value

2 + 3 + 2 + 1 — A branch can disappear while its old allocation coefficient still limits risk. The growth gain was insufficient under the joint risk comparison.

Reproducibility 1/2 — These are bounds on development Sharpe changes at double costs across the four larger multipliers. Each upper endpoint remains negative.

| Configuration | Lowest change | Highest change |
| --- | --- | --- |
| Cash | −0.043 | −0.012 |
| Limited margin | −0.064 | −0.006 |
| 1.0× margin | −0.036 | −0.007 |
| 1.4× margin | −0.057 | −0.009 |

## Related techniques

- [Separating replacement value from reducing incumbent exposure](../techniques/portfolio/scaled-incumbent.md)

## Related leads

- [Separating inactive trading limits from signal simplification](separating-inactive-trading-limits-from-signal-simplification.md)
- [Proportional risk expansion versus selective equity leverage](proportional-risk-expansion-versus-selective-equity-leverage.md)
