# Checking accelerated simulation against a reference

Check an accelerated simulator by comparing each state transition with a reference run on identical inputs. Freeze the market snapshot, calendar, initial balances, resolved parameters, random seed and strategy source. Record the backend actually loaded. An interpreted fallback on both sides can pass without testing the accelerated implementation.

## Finding the first difference

Emit one record per event in dispatch order. Include simulation time, sequence within that timestamp, event type, instrument, order identity, submitted and filled quantities, reference price, adjustments, fees and resulting account state. Use stable identifiers or map generated IDs by first submission. Preserve the original event order.

Compare streams in lockstep and fail if either ends early. Compare discrete fields and monetary values in declared ledger units. If intermediate floating-point features need a tolerance, define it per field before the comparison and still require identical branch decisions. Require the fixture to generate its intended orders, rejections or other transitions.

Suppose two runs begin with $100,000 and both end at $100,050. The reference buys 100 shares at $20 and sells at $20.50. The other buys at $20.01 and sells at $20.51. Both gains are $50 before fees, but the second path used one more dollar at entry. The first divergent fill explains a later rejection under a tighter cash limit.

Save the last matching snapshot and first unmatched records. Reduce the input while preserving that difference, including any warmup needed to reach it. Keep the reduced fixture and original seed. Repeat with a changed source file, failed compilation, fractional prices and a distribution while short.

## Research value

0 + 3 + 0 + 1 — Comparing the first divergent event is a standard debugging step. It narrows the search even when final returns agree.

Reproducibility 2/2 — Run `python3 examples/shadow.py` to locate the first change after removing fees, delaying a bar or dropping the final balance.

## Project evidence

- [Simulator causality and implementation equivalence](../../cases/runtime.md)

## Related techniques

- [Testing that later prices cannot change submitted orders](../simulation/fill-perturbation.md)
- [Matching the effective strategy configuration](../design/resolved-baselines.md)
- [Profiling the event loop by callback and opportunity](../simulation/callback-budget.md)
- [Caching compiled strategies by source dependency and toolchain](../simulation/compiled-dependency-cache.md)
- [Serving history slices without building a full data frame](../simulation/lazy-history-views.md)
- [Testing portfolio conservation independently of the execution engine](../simulation/ledger-conservation.md)
- [Merging sparse minute streams with scheduled callbacks](../simulation/minute-stream-merge.md)
- [Batching independent fill calculations across a native boundary](../simulation/native-broker-batches.md)
- [Packing fixed decision and fill snapshots for repeated simulations](../simulation/packed-market-replay.md)
- [Accelerating decimal accounting with scaled integers](../simulation/scaled-decimal-ledger.md)
- [Isolating sibling imports between strategy variants](../simulation/strategy-import-isolation.md)
- [Reusing instrument objects in high-frequency lookups](../simulation/symbol-interning.md)
- [Separating prepared replay speed from end-to-end latency](../optimization/prepared-replay.md)
