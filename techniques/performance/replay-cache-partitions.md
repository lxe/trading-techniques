# Separating replay caches by the parameters that change each input

One cache keyed by the entire strategy configuration repeats work whenever an unrelated parameter changes. Partition prepared data into independently reusable arrays. Bind every cache to one immutable market snapshot, calendar, ordered universe, strategy version and warmup convention. Within that scope, give each array its own key.

| Prepared input | Parameters that require a new entry |
|---|---|
| Completed daily volatility | Lookback, estimator and floor |
| Intraday observations | Checkpoint offset and last eligible decision time |
| Executable quotes | Decision schedule, signal lag and each distinct exit or rebalance delay |
| Daily weights | Every parameter that can change the daily signal or eligible instruments |

Include an upstream key when a downstream array depends on its values. For example, if the intraday array embeds daily volatility, it must also vary with the volatility key. Treat an unknown parameter as relevant until a dependency review establishes otherwise. Keep cash, holdings and requests private to every run.

## How much reuse to expect

Suppose a grid has six checkpoint offsets, three liquidation cutoffs, two signal lags and ten entry thresholds. The 360 account paths need 18 sets of decision observations and 36 quote arrays if thresholds operate on the prepared observations and lag affects execution only. The daily weights may require just one pass.

Warm the most frequently used entries first. Track builds, hits, evictions and resident bytes by array type. A 16-entry cache cannot hold all 36 quote arrays. Group independent trials by execution schedule or enlarge the cache within a measured memory budget. Preserve trial identifiers and the optimizer’s proposal order.

Repeat the same settings with empty caches, reversed execution order and a forced eviction between two identical requests. Compare ordered trades and daily ledgers. Move only the liquidation cutoff on an early-close week and inspect the validity mask. A reused late checkpoint can silently alter the rolling history used on subsequent days.

## Research value

2 + 3 + 1 + 0 — Separating dependencies reduces redundant builds and exposes stale inputs when a schedule or signal parameter changes.

## Project evidence

- [Partitioning prepared arrays for a parameter sweep](../../cases/study-replay-cache-partitions.md)

## Related techniques

- [Stabilizing a cache key when an optional allocation is empty](../performance/empty-cache-key.md)
- [Precomputing a feature panel for pre-close decisions](../simulation/causal-feature-panel.md)
- [Benchmarking parallel sweeps with deterministic reductions](../optimization/worker-scaling.md)
- [Separating prepared replay speed from end-to-end latency](../optimization/prepared-replay.md)
