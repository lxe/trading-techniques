# Protecting large intraday breakout gains and filtering entries

**Lead W094**

A breakout can lose most of its open gain during the closing hours. Entry confirmation and protection of an existing gain act at different times and require separate tests.

## Proposed rule

At each half-hour decision, measure the favorable excursion in units of the day’s opening price times typical fractional movement by that clock time. Once it reaches 1.5, 2 or 2.5 units, either sell half or trail the best observed price by half a unit. In a separate entry test divide the last 30 minutes of volume by its median for that interval over 14 prior sessions. Require 0.85, 1 or 1.15 times typical volume, or a simultaneous SPY breakout in the same direction.

## Comparison

Keep exits available regardless of the entry filters. Compare each change alone against unchanged Nasdaq trades, then combine them. Attribute turnover, foregone gains and avoided reversals separately in 2008–2014 and 2015–2024.

## Recorded result

The threshold-based profit locks and relative-volume filters failed in development. The team then tested two other changes together. New entries required a same-direction SPY move of at least 0.65 times the typical move, and a trailing exit followed the peak at 1.2 movement units. At double costs the combination lifted 2015–2024 Sharpe by 0.043–0.052 across three active configurations. In 2025–2026 it reduced ordinary-cost Sharpe by 0.127–0.234. Separate tests also found losses in all three configurations for each change at both cost levels. Both were removed.

## Research value

2 + 2 + 1 + 1 — Retesting each part of a selected combination showed that neither retained its development advantage in the later period.

## Related techniques

- [Breakout bands by time of day](../techniques/signals/checkpoint-breakout.md)
- [Testing that later prices cannot change submitted orders](../techniques/simulation/fill-perturbation.md)

## Related leads

- [Asymmetric intraday breakout bands and adaptive memory](asymmetric-intraday-breakout-bands-and-adaptive-memory.md)
- [Early Nasdaq checkpoint and relative volume](early-nasdaq-checkpoint-and-relative-volume.md)
- [Small buffers around volume-weighted breakout exits](small-buffers-around-volume-weighted-breakout-exits.md)

## Sources

- [Beat the Market Revisited: An Independent Replication and Statistical Audit of an Intraday Momentum Strategy](https://www.researchgate.net/publication/413256643_Beat_the_Market_Revisited_An_Independent_Replication_and_Statistical_Audit_of_an_Intraday_Momentum_Strategy)
- [Beat the Market: An Effective Intraday Momentum Strategy for S&P500 ETF (SPY)](https://concretumgroup.com/wp-content/uploads/2026/02/Beat-the-Market.pdf)
