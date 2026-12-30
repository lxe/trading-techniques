# Intraday Nasdaq sizing limits on quiet sessions

**Lead L170**

The exposure ceiling may restrict a volatility-scaled breakout on quiet days.

## Proposed rule

Raise the portfolio intraday gross cap from 1.75 to 1.90 times equity. Divide 1.6% by 14-day daily log-return volatility floored at 0.4%, lifting the size cap from 0.90 to 1.05 or 1.20. Also test a 1.9% target capped at 1.15.

## Comparison

Keep the original caps and separately increase the multiplier for aligned gaps over ten basis points from 1.20 to 1.35.

## Recorded result

In 2015–2024 the three higher exposure limits scored 2.672 to 2.674 portfolio Sharpe versus 2.681 at the original limits. Increasing only the opening gap multiplier scored 2.675. All four variants also lagged at triple costs.

## Research value

1 + 1 + 1 + 1 — The isolated gap multiplier helps diagnose which sizing limit changed performance at higher costs.

Reproducibility 1/2 — The project’s 2015–2024 development runs report these portfolio Sharpe ratios at ordinary, double and triple trading costs. Compare each row with the control in the same column. The daily returns are unavailable.

| Variant | 1× | 2× | 3× |
|---|---:|---:|---:|
| Unchanged portfolio | 2.6810 | 2.4729 | 2.2605 |
| Size cap 1.05 | 2.6732 | 2.4647 | 2.2491 |
| Size cap 1.20 | 2.6722 | 2.4619 | 2.2457 |
| 1.9% target | 2.6738 | 2.4649 | 2.2487 |
| Gap multiplier 1.35 | 2.6753 | 2.4656 | 2.2530 |

## Related leads

- [Relaxing the intraday gross exposure cap](relaxing-the-intraday-gross-exposure-cap.md)
- [Intraday exposure floors in quiet markets](intraday-exposure-floors-in-quiet-markets.md)
- [Minimum widths for an intraday breakout band](minimum-widths-for-an-intraday-breakout-band.md)
