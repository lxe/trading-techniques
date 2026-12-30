# Combining residual trend estimates across horizons

**Lead S5180**

Pooling several stock trend windows might reduce reliance on a single lookback.

## Proposed rule

Compute residual slope times R² over 60, 90 and 126 days. Compare that group with 63 and 126 days and with 45, 90 and 126 days. Average either raw scores or cross-sectional ranks.

## Comparison

Compare with the original single-window ranking across 2011–24 and 2015–24. Check yearly consistency and the full portfolio after costs.

## Recorded result

Across the 2015–24 comparison, averaging multiple trend windows reduced stock Sharpe from 1.474 to 1.115–1.378. The portfolio improved in at most four of nine years outside 2020.

## Research value

1 + 1 + 1 + 1 — Multiple trend windows weaken stock results and rarely improve the account outside 2020.

## Related techniques

- [Ranking smooth market-adjusted trends](../techniques/signals/residual-trend.md)

## Related leads

- [Normalizing a fitted stock trend by volatility](normalizing-a-fitted-stock-trend-by-volatility.md)
