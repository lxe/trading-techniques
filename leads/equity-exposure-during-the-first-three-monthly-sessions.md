# Equity exposure during the first three monthly sessions

**Lead L165**

Recurring contributions may favor broad and technology stocks at the beginning of the month.

## Proposed rule

When equity purchases are allowed and the macro risk allowance exceeds 0.5, add 15 or 25 percentage points of the daily allocation equally to SPY and XLK on trading sessions one through three. Apply the existing gross limit afterward.

## Comparison

Move the 15-point increase to sessions twelve through fourteen and compare both with unchanged exposure.

## Recorded result

Both early-month increases scored about 2.680 portfolio Sharpe in 2015–2024 versus 2.681 without them. They beat the midmonth control at 2.662 but failed to improve on leaving the portfolio alone.

## Research value

1 + 2 + 1 + 1 — A midmonth placebo loses to early exposure, yet neither early allocation improves the unchanged portfolio.

Reproducibility 1/2 — The project’s 2015–2024 development runs report these portfolio Sharpe ratios at ordinary, double and triple trading costs. Compare each row with the control in the same column. The daily returns are unavailable.

| Variant | 1× | 2× | 3× |
|---|---:|---:|---:|
| Unchanged portfolio | 2.6810 | 2.4729 | 2.2605 |
| Early, +15 points | 2.6801 | 2.4707 | 2.2608 |
| Early, +25 points | 2.6804 | 2.4772 | 2.2649 |
| Midmonth control | 2.6623 | 2.4569 | 2.2437 |

## Related techniques

- [Defining event windows in exchange sessions](../techniques/signals/session-calendar.md)

## Related leads

- [Equity demand around the monthly boundary](equity-demand-around-the-monthly-boundary.md)
- [Sector momentum at the start of a month](sector-momentum-at-the-start-of-a-month.md)
