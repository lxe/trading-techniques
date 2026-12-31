# Unbuffered volume-weighted price exits for breakouts

**Lead L157B**

An intraday trend may persist after price returns inside its morning breakout band.

## Proposed rule

Allow entries after a wide first hour. For a long position exit when price falls below the session’s volume-weighted average price. For a short exit when it rises above that average. Remove the price buffer and keep end-of-day liquidation.

## Comparison

Retain the original combined stop with only the opening veto removed to isolate the exit change.

## Recorded result

Removing the veto and using an unbuffered volume-weighted stop produced 2.597 portfolio Sharpe in 2015–2024. That trailed both removing only the veto at 2.637 and keeping the original rules at 2.681.

## Research value

1 + 2 + 1 + 1 — The veto-only control shows the extra cost of removing both the band and the stop buffer.

## Related leads

- [Small buffers around volume-weighted breakout exits](small-buffers-around-volume-weighted-breakout-exits.md)
- [Wider tolerance for reversals around volume-weighted price](wider-tolerance-for-reversals-around-volume-weighted-price.md)
- [Removing the opening-range veto and simplifying exits](removing-the-opening-range-veto-and-simplifying-exits.md)
