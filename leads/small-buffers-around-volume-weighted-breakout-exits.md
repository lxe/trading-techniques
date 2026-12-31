# Small buffers around volume-weighted breakout exits

**Lead L157C**

A narrow allowance around the session’s average traded price may avoid repeated exits during a trend.

## Proposed rule

Remove the opening-range veto. Multiply the opening price by typical absolute movement at the current time of day and by 0.15. Exit longs below session volume-weighted average price minus this amount and shorts above it plus this amount.

## Comparison

Compare an unbuffered stop, a 0.30 coefficient and a five-minute execution delay.

## Recorded result

The 0.15 stop buffer recovered part of the unbuffered loss, raising 2015–2024 Sharpe from 2.597 to 2.649. It still trailed the original 2.681 and increased maximum drawdown from 7.94% to 8.11%.

## Research value

0 + 1 + 0 + 1 — Recovering some lost Sharpe with a small buffer still left a deeper drawdown than the original rule.

## Related leads

- [Unbuffered volume-weighted price exits for breakouts](unbuffered-volume-weighted-price-exits-for-breakouts.md)
- [Wider tolerance for reversals around volume-weighted price](wider-tolerance-for-reversals-around-volume-weighted-price.md)
- [Removing the opening-range veto and simplifying exits](removing-the-opening-range-veto-and-simplifying-exits.md)
