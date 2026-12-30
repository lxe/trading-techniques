# Semiconductor breakouts when Nasdaq exposure is flat

**Lead L164**

A stricter semiconductor breakout could capture price moves missed by a Nasdaq-only intraday strategy.

## Proposed rule

Permit fresh SMH positions only when the QQQ intraday position is flat. Require alignment with the opening gap. Multiply normal breakout band widths by 1.00 to 2.00, then vary the semiconductor weight from 0.30 to 0.70 at 1.50 times the band width.

## Comparison

Reverse gap alignment, widen only the Nasdaq bands and retest the selected fallback on later years.

## Recorded result

At a 0.45 weight and 1.50 times normal band width, the fallback added 0.031 portfolio Sharpe in 2015–2024. In 2025–2026 it reduced Sharpe from 2.244 to 2.065 and annualized growth from 28.11% to 26.54%.

## Research value

2 + 2 + 2 + 1 — The later semiconductor loss reverses an improvement that survived band and weight checks during development.

Reproducibility 1/2 — The project’s 2015–2024 development runs report these portfolio Sharpe ratios at ordinary, double and triple trading costs. Compare each row with the control in the same column. The daily returns are unavailable.

| Variant | 1× | 2× | 3× |
|---|---:|---:|---:|
| Unchanged portfolio | 2.6810 | 2.4729 | 2.2605 |
| Band × 1.50, weight 0.30 | 2.7044 | 2.4880 | 2.2689 |
| Band × 1.50, weight 0.45 | 2.7119 | 2.4923 | 2.2697 |
| Band × 1.50, weight 0.55 | 2.7111 | 2.4927 | 2.2681 |
| Band × 1.50, weight 0.70 | 2.7096 | 2.4867 | 2.2623 |

## Related techniques

- [Conditioning new entries on the overnight gap](../techniques/signals/gap-alignment.md)

## Related leads

- [Sharing intraday capacity with a semiconductor fund](sharing-intraday-capacity-with-a-semiconductor-fund.md)
- [Two gap-aligned breakout markets sharing capital](two-gap-aligned-breakout-markets-sharing-capital.md)
