# Rising correlations among equity sectors

**Lead L185**

Synchronized selling may become visible across sectors before a long-term index trend breaks.

## Proposed rule

Divide 20-day average pairwise return correlation across nine sector funds by the larger of its 252-day counterpart and 0.10. As the ratio rises from 1.10 to 1.30, reduce macro equity and stock trend exposure linearly to a selected floor. Leave short-term dip entries unchanged.

## Comparison

Test each allocation separately, vary both windows, replace the ratio with a difference and invert the trigger.

## Recorded result

With a zero floor and a 1.10–1.30 ratio ramp, portfolio Sharpe rose 0.0809 at baseline costs and 0.0740 at triple costs. Drawdown improved from 6.73% to 6.53%. All twelve ratio settings beat the control at each cost level.

## Research value

2 + 2 + 2 + 1 — The sector correlation ratio improved two equity allocations across a dozen settings and multiple cost levels.

## Project evidence

- [Sector correlation stress response](../cases/correlation.md)

## Related techniques

- [Tracing repeated use of a risk multiplier](../techniques/portfolio/risk-stacking.md)
- [Scaling exposure as sector correlations rise](../techniques/signals/correlation-brake.md)

## Sources

- [Quantpedia study of rising ETF correlations as a market stress signal](https://quantpedia.com/correlation-acceleration-detecting-market-stress-through-rising-etf-correlations/)
