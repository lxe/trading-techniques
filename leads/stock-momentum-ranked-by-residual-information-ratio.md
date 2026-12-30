# Stock momentum ranked by residual information ratio

**Lead L168**

A stock with consistent market-adjusted returns may rank higher after scaling by the variability of those returns.

## Proposed rule

For each daily stock return subtract its estimated market beta times the market return. Rank by the sample mean of those residuals divided by their sample standard deviation over 90 or 126 sessions. Also average the 63- and 126-session ratios.

## Comparison

Compare with the fitted trend of cumulative residuals weighted by goodness of fit and with multiplying that trend by residual volatility.

## Recorded result

Replacing the fitted trend with the residual information ratio cut 2015–2024 portfolio Sharpe from 2.681 to 2.666 at 90 sessions and 2.593 at 126. Averaging the 63- and 126-session ratios yielded 2.650.

## Research value

1 + 1 + 1 + 1 — Alternative residual windows measure the cost of discarding the shape of the cumulative price path.

Reproducibility 1/2 — The project’s 2015–2024 development runs report these portfolio Sharpe ratios at ordinary, double and triple trading costs. Compare each row with the control in the same column. The daily returns are unavailable.

| Variant | 1× | 2× | 3× |
|---|---:|---:|---:|
| Unchanged portfolio | 2.6810 | 2.4729 | 2.2605 |
| 90 sessions | 2.6659 | 2.4568 | 2.2462 |
| 126 sessions | 2.5927 | 2.3839 | 2.1734 |
| 63 and 126 sessions | 2.6503 | 2.4385 | 2.2283 |

## Related techniques

- [Ranking smooth market-adjusted trends](../techniques/signals/residual-trend.md)

## Related leads

- [Monthly selection by market-adjusted stock trends](monthly-selection-by-market-adjusted-stock-trends.md)
- [Normalizing a fitted stock trend by volatility](normalizing-a-fitted-stock-trend-by-volatility.md)

## Sources

- [Residual momentum](https://ideas.repec.org/a/eee/empfin/v18y2011i3p506-521.html)
