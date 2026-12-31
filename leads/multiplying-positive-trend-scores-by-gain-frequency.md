# Multiplying positive trend scores by gain frequency

**Lead L173B**

A stock whose market-adjusted gains occur infrequently may deserve a lower rank.

## Proposed rule

At monthly selection calculate ninety daily stock returns after removing estimated market exposure. Fit a trend to their cumulative sum and multiply its slope by fit quality. Multiply only positive scores by the fraction of positive residual returns. Leave other scores unchanged.

## Comparison

Compare the unmodified score and weighting by the fraction of negative days.

## Recorded result

Multiplying positive trend scores by positive-day frequency added 0.016 portfolio Sharpe in 2015–2024. In 2025–2026 it reduced annualized stock growth from 26.67% to 23.66% and stock Sharpe from 1.681 to 1.441.

## Research value

1 + 2 + 1 + 1 — The later decline appears in both the stock allocation and total portfolio despite earlier savings in fills.

Reproducibility 1/2 — The project’s 2015–2024 development runs report these portfolio Sharpe ratios at ordinary, double and triple trading costs. Compare each row with the control in the same column. The daily returns are unavailable.

| Variant | 1× | 2× | 3× |
|---|---:|---:|---:|
| Unchanged portfolio | 2.7215 | 2.5103 | 2.2924 |
| Frequency multiplier | 2.7374 | 2.5260 | 2.3118 |
| Inverted multiplier | 2.7036 | 2.4992 | 2.2831 |

## Related leads

- [Combining trend rank and frequency of positive residuals](combining-trend-rank-and-frequency-of-positive-residuals.md)
- [Frequency of positive market-adjusted days](frequency-of-positive-market-adjusted-days.md)
