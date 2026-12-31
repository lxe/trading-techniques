# Partial rebalancing of short-horizon stock spreads

**Lead W022**

Trading only part of a mean-reversion target may retain the predictable move while reducing turnover.

## Proposed rule

Estimate relative mispricing across historical index constituents. Compare moving fully to a market-neutral target with moving partway at the following open. Exclude large news shocks separately and fix the residual model before testing.

## Comparison

Charge 3, 6 and 9 basis points per trade with 60 basis points of annual borrow. Measure the gross result by period before attributing the failure to costs.

## Recorded result

Annual turnover of 19 to 51 times capital consumed the earlier gross edge. The later gross performance was weak even before those charges. The archived summary omits the exact partial adjustment fraction.

## Research value

2 + 2 + 1 + 1 — Separating gross deterioration from trading friction shows why reducing order size cannot fully restore an old signal.

Reproducibility 1/2 — The ranges summarize screened variants. Endpoints need not refer to the same parameter setting.

| Period | Gross Sharpe | Double-cost Sharpe |
| --- | --- | --- |
| 2009–2015 | 0.88 to 1.00 | −0.24 to 0.29 |
| 2017–2024 | 0.03 to 0.17 | −1.07 to −0.47 |

## Related techniques

- [Ranking smooth market-adjusted trends](../techniques/signals/residual-trend.md)

## Related leads

- [Weekly reversal across nine market-adjusted sectors](weekly-reversal-across-nine-market-adjusted-sectors.md)
- [Pausing paired trades after spread instability](pausing-paired-trades-after-spread-instability.md)
