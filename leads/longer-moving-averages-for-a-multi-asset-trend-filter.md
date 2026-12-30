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
