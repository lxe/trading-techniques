# Longer moving averages for a multi-asset trend filter

**Lead L179A**

Slower filters might reduce switches caused by brief reversals.

## Proposed rule

Use a 200-session simple moving average for all four trend checks. Keep the asset set and position sizes unchanged.

## Comparison

Count delayed exits and avoided entries against the original horizons.

## Recorded result

The slower checks reduced development Sharpe by 0.024.

## Research value

0 + 1 + 0 + 1 — Four slower filters reduced Sharpe, but the original checks are insufficiently identified.

Reproducibility 1/2 — The project’s 2015–2024 development runs report these portfolio Sharpe ratios at ordinary, double and triple trading costs. Compare each row with the control in the same column. The daily returns are unavailable.

| Variant | 1× | 2× | 3× |
|---|---:|---:|---:|
| Unchanged portfolio | 2.7215 | 2.5103 | 2.2924 |
| 200-day averages | 2.6975 | 2.4900 | 2.2693 |

## Related leads

- [Gold trend ladders in a mixed asset allocation](gold-trend-ladders-in-a-mixed-asset-allocation.md)
- [Two moving averages for each defensive fund](two-moving-averages-for-each-defensive-fund.md)
