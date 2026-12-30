# Smoothing intraday checkpoint decisions

**Lead S5255**

Averaging nearby prices or checking more frequently may reduce dependence on a particular minute.

## Proposed rule

On minute-level QQQ bars, replace the half-hour decision price with a three- or five-minute time-weighted average. Separately require two confirming bars or move checks to 15-, ten- or five-minute grids.

## Comparison

Compare the original half-hour clock under identical costs, then add a one-minute shift. The denser schedule still showed timing sensitivity.

## Recorded result

All smoothing and denser-grid variants lowered portfolio Sharpe by 0.0215–0.1897 at doubled costs. Even the 15-minute grid fell from 1.17 to 0.92 when shifted one minute.

## Research value

2 + 3 + 1 + 1 — Denser sampling still leaves a large one-minute timing penalty, separating checkpoint frequency from execution sensitivity.

## Related techniques

- [Breakout bands by time of day](../techniques/signals/checkpoint-breakout.md)
- [Separating signal sampling times from execution latency](../techniques/validation/decision-clock-shifts.md)

## Related leads

- [Early Nasdaq checkpoint and relative volume](early-nasdaq-checkpoint-and-relative-volume.md)
