# Testing history queries at the decision clock

A history query should return only observations available when the strategy runs. Specify whether the caller wants a fixed number of records, a fixed time span ending now or a span ending at the last scheduled delivery. Those queries can return different data even on a healthy feed.

## Resolve eligibility before slicing

For a decision at time D, require the bar to be complete by D and its release, receipt and processing to precede the decision event. At equal timestamps use the simulator’s event order. Resolve revisions as of D, filter the requested sessions and sort by interval end. A prior-close feature also requires a finalized prior-session bar.

For a duration W with endpoint E, select eligible bar ends in `(E − W, E]`. Choose E independently of missing data. Moving it backward to the last observed row would conceal an outage. For a count N, take the latest N eligible bars within the permitted history, recording any shortfall.

## One-minute fixture with a three-second delivery delay

Assume start-labeled bars, immediate processing and delivery before a simultaneous decision. At 10:00:02 the 09:59 bar has ended but arrives at 10:00:03. The latest scheduled delivery corresponds to a bar ending at 09:59. Delete the bar starting at 09:56 and compare the returned **start labels**.

| Query | Complete feed | With 09:56 missing |
|---|---|---|
| Last five available records | 09:54–09:58 | 09:53–09:55, 09:57–09:58 |
| Five minutes ending at 09:59 | 09:54–09:58 | 09:54–09:55, 09:57–09:58 |
| Five minutes ending at 10:00:02 | 09:55–09:58 | 09:55, 09:57–09:58 |

Advance to 10:00:03 and require the newly delivered bar exactly once. Repeat at the open, an early close and a missing final minute. Log requested bounds, returned bounds, unavailable slots and the caller’s response to an incomplete window. Mutating later rows must leave earlier decisions unchanged.

## Research value

2 + 3 + 1 + 1 — An inclusive history slice can leak the decision bar through a second data path.

## Project evidence

- [Simulator causality and implementation equivalence](../../cases/runtime.md)
- [Intraday bands and lagged volatility threshold](../../cases/breakout.md)
- [Missing intraday activity in historical stress](../../cases/activity.md)

## Related techniques

- [Testing that later prices cannot change submitted orders](../simulation/fill-perturbation.md)
- [Checking which components ran during a stress window](../validation/stress-coverage.md)
- [Converting bar-start timestamps to a common completion clock](../data/bar-label-normalization.md)
- [Precomputing a feature panel for pre-close decisions](../simulation/causal-feature-panel.md)
- [Building session statistics with prefix arrays](../simulation/cumulative-minute-features.md)
- [Resolving overlapping market feeds with explicit precedence](../data/feed-precedence.md)
- [Serving history slices without building a full data frame](../simulation/lazy-history-views.md)
- [Merging sparse minute streams with scheduled callbacks](../simulation/minute-stream-merge.md)
- [Staging monthly Parquet shards before filtering a long history](../data/monthly-parquet-staging.md)
- [Auditing a historical feed against an overlapping reference month](../data/overlap-feed-audit.md)
- [Aligning a funding benchmark with the simulation calendar](../data/point-in-time-rate.md)
- [Reconstructing ex-date distributions in a raw-price simulation](../data/raw-action-accounting.md)
- [Indexing minute bars by instrument and trading session](../simulation/session-offset-index.md)
- [Advancing historical universe records with monotone cursors](../simulation/universe-date-cursor.md)
- [Directional bond drift following policy announcements](../signals/announcement-bond-drift.md)
- [Measuring breakout participation against the same clock interval](../signals/clock-relative-volume.md)
- [Removing a slow rate trend before trading bond duration](../signals/cyclical-yield-factor.md)
- [Using morning credit and rate moves to test afternoon equity direction](../signals/morning-credit-lead.md)
- [Attributing returns to the preceding session’s market state](../validation/lagged-regime-attribution.md)
