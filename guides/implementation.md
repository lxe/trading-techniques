# Implementing and accelerating a trading simulator

A simulator needs a reference calculation small enough to inspect, a market feed with explicit availability times and an account that changes only through recorded events. Use [the two-fill example](simulator.md) to build the first reference. The following steps take it through data ingestion, execution, native replay and comparison with a hosted engine.

## Build the market view

1. [Decode a minute archive](../techniques/cloud/minute-archive-decoding.md) into records keyed by instrument, exchange session and interval. Retain the vendor label as well as the [completion clock](../techniques/data/bar-label-normalization.md).
2. Reconstruct [trades](../techniques/cloud/venue-trade-bars.md) separately from [displayed quotes](../techniques/cloud/venue-book-depth.md). A trade from a second venue can change the high without changing the price available for a sale.
3. Check [feed overlap](../techniques/data/overlap-feed-audit.md) and [daily substitutions](../techniques/cloud/daily-series-substitution.md). Keep coverage gaps explicit. One missing minute at a decision matters more than many unused overnight observations.
4. Run a short calendar including a holiday, a shortened session and an instrument split. Verify [warmup](../techniques/cloud/checkpoint-warmup.md) before measuring the first trade.

## Establish execution behavior

Keep the signed request, fills and remaining quantity as separate fields. If a buy for ten fills four shares and the target is still ten, another request for six duplicates the working remainder. Exercise the [event-order fixture](../techniques/validation/broker-event-order.md), then vary the next quote using [fill perturbation](../techniques/simulation/fill-perturbation.md). Compare the [independent account ledger](../techniques/simulation/ledger-conservation.md) after every event.

The [execution audit guide](bugs.md) groups repeated failures by the repair they require. For an after-tax simulation, start a [separate lot replay](taxes.md) with the reconciled executions.

## Decide what to accelerate

| Measured bottleneck | Implementation change | Comparison that protects behavior |
|---|---|---|
| Repeated file parsing | [Aligned memory maps](../techniques/performance/aligned-market-map.md) and [market packing](../techniques/simulation/packed-market-replay.md) | Decode a random session and the last short session through both paths. |
| Repeated history scans | [Lazy views](../techniques/simulation/lazy-history-views.md) and [prefix statistics](../techniques/simulation/cumulative-minute-features.md) | Truncate the tape at each decision and check every returned observation. |
| Python object access | [Holdings arrays](../techniques/performance/holdings-array-invalidation.md), [guarded attribute access](../techniques/performance/guarded-attribute-cache.md) and [single dictionary probes](../techniques/performance/single-dictionary-probe.md) | Replace an object mid-session and check invalidation. |
| Indicator recomputation | [Extract target calculations](../techniques/performance/extract-target-function.md) and [partition the cache](../techniques/performance/replay-cache-partitions.md) | Change one timing parameter and observe which intermediates rebuild. |
| Calls across the native boundary | [One Zig account loop](../techniques/performance/native-account-loop.md) | Replay the same market and targets, then compare the complete strategy on its own inputs. |
| Log allocation | [Optional order tracing](../techniques/performance/optional-order-trace.md) | Re-enable the trace for finalists and compare summary counts and ending state. |
| Slow searches | [Prepared replay](../techniques/optimization/prepared-replay.md) and [worker scaling](../techniques/optimization/worker-scaling.md) | Repeat one fixed batch with shuffled job order. |

## Match the performance claim to its test

Two archived timers answer different questions. A seven-year replay with detailed tables dropped from 3,513 to 3.37 milliseconds after preparation. A different 21-fund Zig loop reported a 2.70 millisecond median over 3,017 sessions. Their workloads differ. Compare cold starts, prepared repeats and throughput separately, with the same output requirements for both implementations.

The [Zig comparison](../techniques/performance/zig-parity.md) separates broker arithmetic, account state and strategy decisions. A [cloud shadow](../techniques/cloud/shadow-streams.md) can remove feed variation from that comparison. Test independent feeds separately using [vendor lineage](../techniques/corroboration/vendor-lineage.md).

## Run a hosted control

Bind the [compiled modules](../techniques/cloud/build-manifest.md) to the experiment, submit [one identifiable run](../techniques/cloud/remote-run-lifecycle.md) and retrieve [every log page](../techniques/cloud/audit-log-pages.md). Check [chart dates and units](../techniques/cloud/chart-session-map.md) before comparing returns. Record which events were observed and what the platform did not expose. Unobserved transitions remain unverified.
