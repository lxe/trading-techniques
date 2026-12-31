# Exiting a pullback trade near the top of the daily range

**Lead W100B**

A rebound can finish near the high of a narrow trading day without recovering the preceding session’s high. Selling because the close is near today’s high may therefore interrupt a recovery.

## Proposed rule

For existing SPY and XLK pullback positions compute the close minus the low divided by the high minus the low. Treat a zero range as missing. Retain the exit on a close above the preceding high and add an alternative exit above 0.80, 0.85 or 0.90 of today’s range. Apply decisions after the close is known.

## Comparison

Leave entry conditions unchanged. Compare with the existing exit and an inverted range condition. Isolate trades where only the new condition was true, since those are the decisions whose outcomes could change.

## Recorded result

The additional exit reduced annual growth by 0.07 to 0.24 percentage points and double-cost development Sharpe by 0.004 to 0.021. Even the inverted comparison performed better across all four account models.

## Research value

1 + 2 + 1 + 1 — The result distinguishes a useful entry variable from an unsuccessful attempt to use its opposite as an exit signal.

## Related techniques

- [Filtering pullbacks by position within the daily range](../techniques/signals/range-position.md)

## Related leads

- [Buying low closes inside long-term uptrends](buying-low-closes-inside-long-term-uptrends.md)
- [Separating inactive trading limits from signal simplification](separating-inactive-trading-limits-from-signal-simplification.md)

## Sources

- [Quantpedia review of internal bar strength from 2013 to 2026](https://quantpedia.com/buy-the-panic-skip-the-euphoria-the-internal-bar-strength-effect-thirteen-years-later-2013-2026/)
- [The IBS Effect: Mean Reversion in Equity ETFs](https://www.naaim.org/wp-content/uploads/2014/04/00V_Alexander_Pagonidis_The-IBS-Effect-Mean-Reversion-in-Equity-ETFs-1.pdf)
