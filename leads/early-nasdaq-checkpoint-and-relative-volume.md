# Early Nasdaq checkpoint and relative volume

**Lead S4856**

A check fifteen minutes after the open may capture earlier movement, while volume could screen out false starts.

## Proposed rule

Add a 09:45 Eastern QQQ checkpoint. Separately require volume at least 0.80 or 1.00 times its reference, or apply exposure multipliers of 1.2 and 0.8 according to participation.

## Comparison

Compare with the unchanged schedule over 2018–24 and reverse the volume tilt. The opposite tilt beat the intended direction.

## Recorded result

The earlier checkpoint reduced intraday Sharpe from 2.138 to 1.965. Relative-volume cutoffs gave 1.725 and 1.627. Reversing the size tilt beat the intended direction, 2.131 versus 2.069.

## Research value

1 + 2 + 1 + 1 — The earlier checkpoint weakens entries and reversing the volume tilt improves the intended comparison.

Reproducibility 1/2 — The 2018–2024 Nasdaq replay reports Sharpe for the same two schedules as trading costs rise. Subtract the original in each column. The early checkpoint costs 0.173 at baseline and 0.217 at triple costs.

| Schedule | 1× costs | 2× costs | 3× costs |
|---|---|---|---|
| Original | 2.138 | 1.770 | 1.397 |
| Add 09:45 | 1.965 | 1.575 | 1.180 |

## Related techniques

- [Measuring breakout participation against the same clock interval](../techniques/signals/clock-relative-volume.md)

## Related leads

- [Short-dated volatility and participation filters](short-dated-volatility-and-participation-filters.md)
