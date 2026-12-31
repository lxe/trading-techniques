# Combining trend rank and frequency of positive residuals

**Lead L173A**

Steady gains may distinguish sustained demand from a few isolated jumps.

## Proposed rule

At monthly stock selection subtract estimated market beta times the market return from each of ninety stock returns. Rank the fitted slope times fit quality of the cumulative residuals and the fraction of positive residual days separately. Combine their cross-sectional percentile ranks with 80% and 20% weights.

## Comparison

Compare trend alone, invert the positive-day rank and vary its weight.

## Recorded result

The 20% rank blend raised 2015–2024 stock Sharpe from 1.274 to 1.331 and portfolio Sharpe from 2.722 to 2.739. Increasing the blend to 30% reduced portfolio Sharpe to 2.720.

## Research value

0 + 1 + 0 + 1 — Varying the consistency weight shows the gain vanishing as the second rank gets more influence.

Reproducibility 1/2 — The project’s 2015–2024 development runs report these portfolio Sharpe ratios at ordinary, double and triple trading costs. Compare each row with the control in the same column. The daily returns are unavailable.

| Variant | 1× | 2× | 3× |
|---|---:|---:|---:|
| Unchanged portfolio | 2.7215 | 2.5103 | 2.2924 |
| 10% blend | 2.7362 | 2.5228 | 2.3099 |
| 15% blend | 2.7271 | 2.5160 | 2.3014 |
| 20% blend | 2.7391 | 2.5250 | 2.3128 |
| 25% blend | 2.7300 | 2.5189 | 2.3038 |
| 30% blend | 2.7198 | 2.5054 | 2.2922 |

## Related leads

- [Multiplying positive trend scores by gain frequency](multiplying-positive-trend-scores-by-gain-frequency.md)
- [Frequency of positive market-adjusted days](frequency-of-positive-market-adjusted-days.md)
