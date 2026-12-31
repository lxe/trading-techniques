# Minimum widths for an intraday breakout band

**Lead L209**

A narrow breakout band may trigger trades whose expected move cannot cover execution costs.

## Proposed rule

Compare minimum widths of 0.0035, 0.0045 and 0.0055 in fractional return units with tapering exposure below 0.006. Separately test a floor on volatility used for position sizing.

## Comparison

Inspect exposure caps before interpreting an unchanged result. Compare 2008–2014 with 2015–2024.

## Recorded result

The band changes cut development Sharpe by 0.038–0.248 and also hurt the earlier period. Sizing floors of 0.012 and 0.016 had no effect because the position cap already bound.

## Research value

2 + 3 + 2 + 1 — Two volatility floors never bind and widening the actual breakout band hurts both historical periods.

## Related techniques

- [Breakout bands by time of day](../techniques/signals/checkpoint-breakout.md)
- [Testing a neighborhood around a cutoff](../techniques/validation/threshold-neighborhood.md)

## Related leads

- [Intraday exposure floors in quiet markets](intraday-exposure-floors-in-quiet-markets.md)

## Sources

- [Reducing entry costs for US stock breakouts](https://www.quantconnect.com/forum/discussion/21585/breakout-entries-on-us-stocks-eat-most-of-the-edge-how-do-you-cut-entry-cost)
