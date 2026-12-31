# Blending monthly and quarterly pension rebalancing signals

**Lead L220**

Investors tracking a quarterly asset mix can trade in the opposite direction to investors resetting monthly when the two periods show opposite stock and bond returns.

## Proposed rule

For each of SPY, XLK, EFA and EEM subtract the IEF return over the same period. Negate monthly relative performance, divide by 4% and clip to ±1. In March, June, September and December average this score with the quarter-to-date equivalent scaled by 4% times the square root of three. Leave other months unchanged.

## Comparison

Compare monthly signals alone, retaining them only on sign agreement, reversing the quarterly term and applying a rolling 63-session signal every month. Replay competing positions under each funding model.

## Recorded result

The initial blend cut turnover by 4.2% and gained 0.024 Sharpe at doubled costs in one 2015–2024 screen. A 160-simulation portfolio replay found gains in only three to five of nine years excluding 2020. All four funding models lost Sharpe during 2008–2014.

## Research value

2 + 3 + 2 + 1 — A cheaper turnover profile and a convincing sign placebo failed to predict the joint portfolio result in earlier history.

Reproducibility 1/2 — These are reported 2008–2014 portfolio Sharpe changes across four models and drawdown magnitudes in the unleveraged margin model. Daily paths are unavailable.

| Rule | Sharpe change | Drawdown |
| --- | --- | --- |
| Monthly only | 0 | 5.08% |
| Equal blend | −0.022 to −0.015 | 5.50% |
| Require agreement | −0.013 to −0.001 | 5.38% |

## Related techniques

- [Estimating rebalancing pressure from portfolio drift](../techniques/signals/allocation-drift.md)

## Related leads

- [Relative pension demand for long Treasuries](relative-pension-demand-for-long-treasuries.md)
- [Extending pension sizing to a second bond basket](extending-pension-sizing-to-a-second-bond-basket.md)
- [Stock and bond correlation as a filter on rebalancing trades](stock-and-bond-correlation-as-a-filter-on-rebalancing-trades.md)
