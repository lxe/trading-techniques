# Testing lagged option skew against equity returns

**Lead S4809**

Changes in equity option skew may appear predictive when options keep trading after the underlying closes.

## Proposed rule

Subtract implied volatility of a 103% strike call from a 97% strike put at 30 days to expiration. Measure changes over five, ten and twenty sessions. Account for options closing at 16:15 Eastern versus equities at 16:00.

## Comparison

Separate overnight and intraday returns and delay entry another session. Remove March 2020 to check concentration.

## Recorded result

A one-session skew lag produced an apparent correlation of −0.0898 with subsequent SPY returns. After accounting for the later options close and excluding 2020, five-, ten- and twenty-day skew strategies had Sharpe of −0.394, −0.272 and −0.129.

## Research value

3 + 3 + 2 + 1 — A later options close compromises the apparent lead, and the clock-adjusted tests excluding 2020 all lose.

Reproducibility 1/2 — The skew screen split the correlation with subsequent SPY returns by period for a delayed five-session holding window. The record gives a range for 2020. The correlations outside that year have the opposite sign. Recomputing them requires the daily option surface.

| Period | Correlation |
|---|---|
| 2010–2019 | +0.0369 |
| 2020 | −0.389 to −0.302 |
| 2021–2024 | +0.0230 |

## Related leads

- [Option-surface filters for Nasdaq entries](option-surface-filters-for-nasdaq-entries.md)
- [Option data as an additional macro warning](option-data-as-an-additional-macro-warning.md)

## Sources

- [Cboe DataShop interval quotes for listed options](https://datashop.cboe.com/option-quote-intervals)
