# A seasonal floor on total gold exposure

**Lead L239**

A turn-of-year gold position can overlap with defensive and trend positions that already own gold.

## Proposed rule

From December 21 through January 18 aggregate all existing GLD weights. Buy only the positive gap to a 30% target, first from Treasury bills and then eligible liquid funds. A portfolio already at 22% needs eight additional percentage points.

## Comparison

Vary the floor from 25% to 35%. Move entry to December 18 or 24 and exit to January 14 or 22. Shift the complete window to June and September. Test actual moving holiday dates separately.

## Recorded result

The fixed window improved development Sharpe in all four portfolio models. Other seasonal tests around four moving holidays failed the portfolio hurdle. This evidence cannot attribute the move to physical restocking.

## Research value

2 + 2 + 1 + 1 — Netting an existing position before sizing isolates the extra seasonal exposure and limits duplication.

Reproducibility 1/2 — The table compares reported portfolio Sharpe changes at doubled costs. Earlier observations are a historical stress check.

| Funding | 2015–2024 | 2008–2014 |
| --- | --- | --- |
| Cash | +0.048 | +0.049 |
| Limited margin | +0.056 | +0.049 |
| Margin at 1.0× | +0.051 | +0.047 |
| Margin at 1.4× | +0.054 | +0.052 |

## Related techniques

- [Finding calendar shortcuts in strategy code](../techniques/validation/calendar-literal-audit.md)
- [Tracing repeated use of a risk multiplier](../techniques/portfolio/risk-stacking.md)

## Related leads

- [Moving festival dates as a check on seasonal gold demand](moving-festival-dates-as-a-check-on-seasonal-gold-demand.md)
- [Applying a common gold cap to a separate fixed allocation](applying-a-common-gold-cap-to-a-separate-fixed-allocation.md)
