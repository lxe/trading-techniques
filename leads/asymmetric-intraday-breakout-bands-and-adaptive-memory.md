# Asymmetric intraday breakout bands and adaptive memory

**Lead W077**

Market declines and rallies may require different noise bands, especially when old observations become stale.

## Proposed rule

Multiply the usual long and short bands by 0.95 and 1.05, then widen the asymmetry to 0.90 and 1.10 or 0.85 and 1.15. Separately replace the average over 10, 14 and 20 prior moves at the same clock time with an exponentially weighted estimate.

## Comparison

Reverse the asymmetry. Compare median, trimmed and exponential estimates under unchanged entry times and cost assumptions.

## Recorded result

All asymmetric settings hurt across three intraday account models. A 14-session exponential estimate helped in 2008–2014 but cost 0.55 to 0.64 percentage points of annual growth in the later margin simulations.

## Research value

2 + 2 + 1 + 1 — A faster estimator improved two stressful intervals while reducing growth over the broader development period.

## Related techniques

- [Breakout bands by time of day](../techniques/signals/checkpoint-breakout.md)

## Related leads

- [Protecting large intraday breakout gains and filtering entries](protecting-large-intraday-breakout-gains-and-filtering-entries.md)
- [Minimum widths for an intraday breakout band](minimum-widths-for-an-intraday-breakout-band.md)

## Sources

- [Beat the Market Revisited: An Independent Replication and Statistical Audit of an Intraday Momentum Strategy](https://www.researchgate.net/publication/413256643_Beat_the_Market_Revisited_An_Independent_Replication_and_Statistical_Audit_of_an_Intraday_Momentum_Strategy)
- [Beat the Market: An Effective Intraday Momentum Strategy for S&P500 ETF (SPY)](https://concretumgroup.com/wp-content/uploads/2026/02/Beat-the-Market.pdf)
