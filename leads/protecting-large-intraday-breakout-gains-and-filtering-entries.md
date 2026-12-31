# Protecting large intraday breakout gains and filtering entries

**Lead W094**

A breakout can lose most of its open gain during the closing hours. Entry confirmation and protection of an existing gain act at different times and require separate tests.

## Proposed rule

At each half-hour decision, measure the favorable excursion in units of the day’s opening price times typical fractional movement by that clock time. Once it reaches 1.5, 2 or 2.5 units, either sell half or trail the best observed price by half a unit. In a separate entry test divide the last 30 minutes of volume by its median for that interval over 14 prior sessions. Require 0.85, 1 or 1.15 times typical volume, or a simultaneous SPY breakout in the same direction.

## Comparison

Keep exits available regardless of the entry filters. Compare each change alone against unchanged Nasdaq trades, then combine them. Attribute turnover, foregone gains and avoided reversals separately in 2008–2014 and 2015–2024.

## Evidence limitation

No outcome is recorded for these particular triggers. A wider unconditional stop tests a different intervention.

## Research value

2 + 2 + 1 + 0 — Separating exits from entry selection prevents fewer trades from receiving credit for preserving open gains.

## Related techniques

- [Breakout bands by time of day](../techniques/signals/checkpoint-breakout.md)

## Related leads

- [Asymmetric intraday breakout bands and adaptive memory](asymmetric-intraday-breakout-bands-and-adaptive-memory.md)
- [Early Nasdaq checkpoint and relative volume](early-nasdaq-checkpoint-and-relative-volume.md)
- [Small buffers around volume-weighted breakout exits](small-buffers-around-volume-weighted-breakout-exits.md)
