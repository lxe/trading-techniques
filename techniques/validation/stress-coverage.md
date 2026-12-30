# Checking which components ran during a stress window

Establish which components a historical stress replay actually exercised before attributing a portfolio result to them. A profitable daily component can mask a minute strategy that never received enough history to evaluate a single decision.

## Account for every scheduled decision

Generate expected checkpoints from the frozen component configuration, listing intervals and exchange calendars. Include the lookback preceding the stress period. For each component, instrument, resolution and scheduled time, record one terminal decision outcome and the reason for it.

| Outcome | Evidence to retain |
|---|---|
| Could not evaluate | Missing instrument, incomplete warmup, late input, invalid field or disallowed fallback |
| Evaluated without a trigger | Feature values and comparison against the frozen threshold |
| Triggered without an order | Existing exposure, position limit, minimum lot, netting or another binding constraint |
| Produced an order intent | Intent ID and links to submissions, acknowledgements, rejections, partial fills and exits |

The first column partitions decision opportunities. Count broker events separately because one decision may produce several fills. Track substitute data, the first valid evaluation, opening holdings brought into the window and time with nonzero exposure. A component can lose money on inherited positions without submitting a new entry.

## Diagnose a silent component

Suppose a strategy requires a prior-month minute-volume profile. Daily prices cover a crisis year but the necessary minute history is absent. Report the daily-only result with that limitation. Compare it with a replay explicitly disabling the intraday rule. Equality is a clue, so inspect the decision records for the cause.

Use a small fixture known to trigger each component. Restore missing history and replay with parameters unchanged. Reconcile all scheduled decisions, positions, fills and exits. If valid features still produce zero triggers, report genuine inactivity. That supports a statement about the rule’s behavior in that window, while providing no evidence about its execution under stress.

## Research value

2 + 3 + 1 + 1 — A crisis replay can appear safe because a missing input disabled the intended strategy.

Reproducibility 2/2 — Run `python3 examples/coverage.py` to check participation in four recorded summaries. The counters alone cannot identify the cause of inactivity.

## Project evidence

- [Missing intraday activity in historical stress](../../cases/activity.md)
- [Execution switches that rarely bind](../../cases/sparse.md)

## Related techniques

- [Counting decisions a rule actually changes](../design/intervention-counts.md)
- [Testing history queries at the decision clock](../data/history-boundary.md)
- [Checking data eligibility before a simulation starts](../data/data-eligibility-matrix.md)
- [Resolving overlapping market feeds with explicit precedence](../data/feed-precedence.md)
- [Invalidating binary market caches when inputs change](../data/market-cache-freshness.md)
- [Staging monthly Parquet shards before filtering a long history](../data/monthly-parquet-staging.md)
- [Indexing minute bars by instrument and trading session](../simulation/session-offset-index.md)
- [Resuming metered data acquisition from an immutable raw cache](../data/vendor-download-manifest.md)
- [Distinguishing daily crisis deductions from stressed fill costs](../validation/crisis-return-haircut.md)
- [Attributing returns to the preceding session’s market state](../validation/lagged-regime-attribution.md)
