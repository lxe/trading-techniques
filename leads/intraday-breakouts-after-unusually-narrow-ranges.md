# Intraday breakouts after unusually narrow ranges

**Lead S5515**

Quiet price action before a breakout might signal that a larger move is imminent.

## Proposed rule

Compare a prior daily range narrower than the preceding six with an opening-hour range below 0.65 times its reference range. Apply the conditions separately to TLT, GLD and QQQ. Wait for the opening hour to finish.

## Comparison

Keep the underlying breakout checkpoints fixed. Compare unconditional entries and record the number blocked by each condition.

## Recorded result

All six variants hurt the portfolio at double costs. Sharpe changes ranged from −0.125 to −0.053 in 2015–2024 and −0.115 to −0.011 in 2008–2014.

## Research value

1 + 1 + 1 + 1 — Daily and intraday compression tests both weakened the strategy under stressed costs.

## Related techniques

- [Breakout bands by time of day](../techniques/signals/checkpoint-breakout.md)

## Related leads

- [Minimum widths for an intraday breakout band](minimum-widths-for-an-intraday-breakout-band.md)
- [Removing the first-hour range veto](removing-the-first-hour-range-veto.md)
