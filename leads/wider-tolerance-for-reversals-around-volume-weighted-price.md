# Wider tolerance for reversals around volume-weighted price

**Lead L157D**

More volatile semiconductor trades may require greater tolerance for temporary reversals than Nasdaq trades.

## Proposed rule

Remove the first-hour veto and use a buffer equal to 0.30 times opening price times the usual absolute fractional move at the current checkpoint. Exit longs below volume-weighted price minus that buffer and shorts above it plus the buffer.

## Comparison

Compare 0.15 and zero buffers separately for each fund before combining positions.

## Recorded result

At ordinary costs the 0.30 and 0.15 stop buffers both returned 2.649 portfolio Sharpe in 2015–2024. Tripling costs left 2.218 for the larger buffer versus 2.223 for the smaller and 2.260 for the original rule.

## Research value

0 + 1 + 0 + 1 — The larger buffer supplies a narrow sensitivity check whose distinction appears mainly at triple costs.

## Related leads

- [Unbuffered volume-weighted price exits for breakouts](unbuffered-volume-weighted-price-exits-for-breakouts.md)
- [Small buffers around volume-weighted breakout exits](small-buffers-around-volume-weighted-breakout-exits.md)
- [Removing the opening-range veto and simplifying exits](removing-the-opening-range-veto-and-simplifying-exits.md)
