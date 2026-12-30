# Comparing trailing exits with fixed payoff targets on channel breaks

A channel breakout enters after a completed close exceeds the highest high of the preceding N sessions. Exclude the current bar from the channel. To separate the entry from the exit hypothesis, reuse the same entry opportunities in two simulations. One closes at a fixed gain or loss in units of average true range. The other follows the best observed price with a trailing stop. Use an explicit rule for when a newly calculated stop first becomes executable.

## A reproducible pair of exits

As an illustration use forty prior sessions for the channel. Each session’s true range is the greatest of high minus low, absolute high minus previous close and absolute low minus previous close. Calculate its twenty-session arithmetic mean through the signal close. Compare that close strictly with the prior channel and enter at the next open. Both variants begin with a stop 1.5 mean ranges from the fill. Freeze the initial range for the fixed target three ranges away.

For a long trade, first process gaps through the existing stop or target, then intraday touches. After the session ends, update the highest high since entry and calculate a candidate stop two current mean ranges below it. The greater of this candidate and the old stop becomes active next session. Mirror the logic for shorts, using the lowest low and the smaller stop. Never widen a stop after a volatility spike.

For a long filled at 100 with average true range of 2, a 1.5-range initial stop sits at 97. A fixed three-range gain exits at 106. Under a trailing rule, a peak at 105 with unchanged range moves the stop to 101. If range later doubles, retain the higher of the old and new long stops to avoid unintentionally increasing risk. A subsequent opening gap to 98 can still produce a fill below 101.

## Ambiguous fills and opportunity matching

A stop crossed by the opening gap fills at the available market price plus adverse slippage. A limit target requires a qualifying executable price. When both barriers fall inside one daily bar, resolve order with finer observations or assume the stop happened first and report the opposite bound too.

Use isolated trades to compare exits on every identical entry, then replay a single portfolio that must exit before re-entering. Report the difference in skipped opportunities and the share of gains attributable to the largest trends. For currency contracts, document the quotation direction before translating long and short positions.

## Research value

1 + 2 + 1 + 0 — An explicit update order resolves ambiguous stops in bar-based trend systems.

## Method reference

- [Changes to breakout exits in a 2025 trading review](https://www.reddit.com/r/algotrading/comments/1q25jpe/)

## Project evidence

- [Comparing trailing exits with fixed payoff targets on channel breaks](../../cases/study-channel-chandelier.md)

## Related techniques

- [Scoring insurance separately from growth](../validation/risk-objective.md)
- [Measuring dependence on a single crisis](../validation/event-concentration.md)
