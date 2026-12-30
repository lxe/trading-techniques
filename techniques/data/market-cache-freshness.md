# Invalidating binary market caches when inputs change

Reuse a market cache only when it represents the requested inputs and transformation. A newer cache timestamp alone cannot establish that the file set, contents and processing rules are unchanged.

## Define cache identity

Enumerate the exact inputs for the requested instruments, sessions and warmup. Sort by stable path and record each source’s version, byte length, schema and content digest. Include daily prices, actions, rates and volatility series if the cache consumes them. Record modification times for quick rejection, but check content or an immutable source version before declaring a match.

Include the calendar version, symbol mapping, adjustment policy, bar-label convention, feed ranking, transformation version and output schema. Serialize these fields deterministically and use their digest as the snapshot ID. If a mandatory input disappears, run the eligibility check before rebuilding.

For example, a Wednesday cache begins in 2015. On Thursday someone restores a 2008–14 partition bearing Monday’s modification time. A newest-file check can miss the addition. A manifest for a requested 2008 start must change, and the rebuilt store should contain the restored symbols in its earliest sessions.

## Publish a complete snapshot

Build from pinned source versions in a temporary location. If inputs are mutable, recheck the manifest before publishing and discard the build on any change. Validate array shapes, ordered keys, timestamp bounds and content digests. Publish the completed version and atomically replace the pointer to it. Readers resolve that pointer once per run and retain access to their chosen version.

Test file additions, removals, same-size replacements with preserved times and a calendar change with identical market data. Each relevant change should invalidate the old snapshot. An unrelated file should leave it reusable. Interrupt a writer before publication and confirm that an existing reader can still finish with the old arrays.

## Research value

1 + 2 + 1 + 0 — A correct strategy can silently run on obsolete data for an entire sweep.

## Project evidence

- [Invalidating binary market caches when inputs change](../../cases/study-market-cache-freshness.md)

## Related techniques

- [Checking which components ran during a stress window](../validation/stress-coverage.md)
- [Matching the effective strategy configuration](../design/resolved-baselines.md)
