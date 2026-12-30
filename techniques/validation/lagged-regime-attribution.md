# Attributing returns to the preceding session’s market state

Determine which market conditions preceded the portfolio’s gains and losses. Label each portfolio return by the state observable at the start of its interval. A label computed from the same interval’s closing price can classify a rebound using the rebound itself.

## Align benchmark and portfolio sessions

Choose a benchmark, adjustment basis, lookback N, observation cutoff and equality rule. One specification compares the last completed benchmark close with the mean of the N consecutive benchmark closes ending there. Assign “above” for close at or above the mean and “below” otherwise.

For each interval, locate the last scheduled benchmark close that should be available at its start. Check the actual release and receipt times, including event order when the cutoff equals the close. Map holidays with the respective exchange calendars. A late bar, an incomplete lookback or an observation beyond a declared age limit yields “unknown” under a strict policy. Avoid shifting rows by one in a merged table when the calendars differ.

Suppose Monday’s close of 99 is below the trailing average of 100. With that result available before Tuesday’s interval begins, Tuesday’s 2% gain belongs to “below” even if the benchmark subsequently closes at 105.

## Reconcile the buckets

For each state report all intervals, intervals with exposure, mean net return across all intervals in that state and the sum of those returns. Define exposure consistently, for example as nonzero gross holdings at interval start. Keep flat periods and report unknown states separately.

Eighty days averaging 0.10% contribute eight percentage points to the arithmetic sum. Twenty days averaging 0.20% contribute four. Counts and sums should reconcile to the full history. These contributions do not measure compounded profit. Testing whether the strategy should sit out a state requires a new replay with explicit exits and re-entry costs.

## Research value

1 + 2 + 1 + 1 — A regime known only after the close can make retrospective protection look actionable.

## Method reference

- [Comparing three months of live trades with a 13-year backtest](https://www.reddit.com/r/algotrading/comments/1yst70c/)
- [Assessing a 960-trade backtest and its fill assumptions](https://www.reddit.com/r/algotrading/comments/1yk6c47/)

## Project evidence

- [Attributing returns to the preceding session’s market state](../../cases/study-lagged-regime-attribution.md)

## Related techniques

- [Testing history queries at the decision clock](../data/history-boundary.md)
- [Checking which components ran during a stress window](../validation/stress-coverage.md)
