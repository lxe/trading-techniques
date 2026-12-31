# Stabilizing a cache key when an optional allocation is empty

A portfolio blend may run at every price update even when all daily allocations stay constant. Inspect the keys for the empty case before optimizing the blend itself. A common Python fallback builds a new mapping on each call.

    weights = supplied_weights or {}
    key = (id(weights), len(weights))

A fresh object can give identical inputs different keys. Python may also reuse an address after the old object dies. A benchmark can therefore appear to hit the cache reliably until another allocation changes the order of memory reuse.

Represent a deliberately empty allocation by a stable value such as an empty tuple. Keep unavailable data distinct if it means “retain the old target.” For nonempty inputs use a frozen representation or a revision counter updated on every mutation. Object identity plus length cannot detect a weight changing from 0.2 to 0.3.

Record hit counts for empty, active and newly cleared allocations separately. Force a same-length mutation, change the risk state, and call the blend twice after each change. Compare the result with uncached evaluation. Test that changing a returned mapping cannot corrupt the next hit.

## Research value

3 + 2 + 2 + 1 — An empty mapping created as a fallback defeats identity-based reuse and can make hit rates depend on unrelated allocations.

Reproducibility 1/2 — The case gives two before-and-after comparisons for a bundled patch. No separate timing was recorded for the empty key.

## Project evidence

- [Empty allocation in a frequently evaluated portfolio blend](../../cases/study-empty-cache-key.md)

## Related techniques

- [Refreshing a compact holdings array when membership changes](../performance/holdings-array-invalidation.md)
- [Separating replay caches by the parameters that change each input](../performance/replay-cache-partitions.md)
- [Invalidating binary market caches when inputs change](../data/market-cache-freshness.md)
