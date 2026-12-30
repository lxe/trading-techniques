# Allocating risk between daily and intraday strategies

**Lead L158**

An underweighted intraday component could improve diversification more than redistributing the daily portfolio.

## Proposed rule

Estimate daily-component correlations. Under near-zero correlation, target intraday volatility equal to core volatility times the ratio of intraday to core Sharpe. Test adding semiconductor trades to Nasdaq exposure. Expand invested core weight separately only under full macro participation above the 200-day equity average.

## Comparison

Recompute using stressed intraday costs. Require a regional-bank breakout candidate to beat inverted gap alignment before inclusion.

## Recorded result

In 2015–2024 the intraday strategy had correlations of −0.033 to −0.010 with the three daily allocations. Simply increasing the daily allocation multiplier from 0.85 to 0.90 or 0.95 cut portfolio Sharpe from 2.681 to 2.669 or 2.660. Low correlation alone did not establish a profitable sizing change.

## Research value

1 + 2 + 1 + 1 — Low component correlations motivate a sizing test but do not establish that the proposed volatility allocation is attainable.

Reproducibility 1/2 — The project’s 2015–2024 development runs report these portfolio Sharpe ratios at ordinary, double and triple trading costs. Compare each row with the control in the same column. The daily returns are unavailable.

| Variant | 1× | 2× | 3× |
|---|---:|---:|---:|
| Unchanged portfolio | 2.6810 | 2.4729 | 2.2605 |
| Daily allocation × 0.90 | 2.6688 | 2.4625 | 2.2552 |
| Daily allocation × 0.95 | 2.6595 | 2.4573 | 2.2534 |

## Related techniques

- [Testing a new strategy in a shared account](../techniques/portfolio/marginal-contribution.md)

## Related leads

- [Increasing the intraday risk budget](increasing-the-intraday-risk-budget.md)
- [Monthly risk budgets across three strategies](monthly-risk-budgets-across-three-strategies.md)
