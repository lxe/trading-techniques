# Skipping recent sessions in a stock ranking

**Lead L180D**

Recent reversals can contaminate a longer-horizon momentum score.

## Proposed rule

Omit the newest 0, 10, 15 or 21 sessions when ranking stocks. Keep stock eligibility, weighting and execution dates fixed.

## Comparison

Compare against the original skip convention on identical selection dates.

## Recorded result

All reported alternatives reduced development Sharpe, by 0.003–0.034.

## Research value

0 + 1 + 0 + 1 — Several skip lengths lose ground, with the original stock score and skip length left implicit.

Reproducibility 1/2 — The project’s 2015–2024 development runs report these portfolio Sharpe ratios at ordinary, double and triple trading costs. Compare each row with the control in the same column. The daily returns are unavailable.

| Variant | 1× | 2× | 3× |
|---|---:|---:|---:|
| Unchanged portfolio | 2.7215 | 2.5103 | 2.2924 |
| Omit 0 sessions | 2.7186 | 2.5064 | 2.2936 |
| Omit 10 sessions | 2.6877 | 2.4813 | 2.2658 |
| Omit 15 sessions | 2.6877 | 2.4771 | 2.2639 |
| Omit 21 sessions | 2.6925 | 2.4817 | 2.2649 |

## Related leads

- [Partial intraday size just above the volatility cutoff](partial-intraday-size-just-above-the-volatility-cutoff.md)
