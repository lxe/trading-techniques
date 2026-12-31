# Matching the effective strategy configuration

Use a pair of otherwise identical runs to isolate the effect of one change. Export the final settings after applying defaults, environment overrides and per-symbol rules. Include the exchange calendar, data versions, adjustment policy, sizing units, order delay, fees, borrowing rules, random seed and initial account state.

## Detecting an inherited limit

Two runs both specify a 20-day lookback and 10% annual volatility target. One inherits a default that caps exposure at 100%, while the other inherits 120%. When the volatility estimate reaches 8%, the unconstrained target is 125%. The accounts therefore carry 100% and 120% into the same overnight gap.

Export the merged configuration after defaults, subscription resolution and account selection. Diff those values before computing a return difference. Then replay the old signal under the new runner with the old cap explicitly restored. If the gain disappears, assign it to the leverage change and retain the original comparison as a configuration error.

## The disabled-change check

Compare normalized values, preserving priority order in symbol lists. Reject any difference outside the declared change set. Run the new engine with the change disabled and locate the earliest divergence in inputs, decisions or orders. Matching settings do not guarantee identical behavior when the code that interprets them has changed.

## Research value

1 + 3 + 1 + 1 — Defaults can alter leverage, data and execution in every comparison without changing a strategy file.

## Project evidence

- [A bond allocation was reversed while a hedge correction survived](../../cases/study-component-rollback.md)
- [Mismatched daily strategy defaults](../../cases/control.md)
- [Discrete contract capacity](../../cases/scale.md)

## Related techniques

- [Freezing a hypothesis before validation](../design/frozen-tests.md)
- [Counting decisions a rule actually changes](../design/intervention-counts.md)
- [Caching compiled strategies by source dependency and toolchain](../simulation/compiled-dependency-cache.md)
- [Invalidating binary market caches when inputs change](../data/market-cache-freshness.md)
- [Isolating sibling imports between strategy variants](../simulation/strategy-import-isolation.md)
- [Resuming metered data acquisition from an immutable raw cache](../data/vendor-download-manifest.md)
- [Generating reversible source variants for backtest sweeps](../simulation/variant-isolation.md)
- [Encoding a search grid without replacement](../optimization/grid-encoding.md)
