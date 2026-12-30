# Refreshing a compact holdings array when membership changes

A simulator that values a portfolio many times between trades can avoid repeated dictionary traversal. Keep the public mapping from instrument to holding, and build parallel arrays of references to the active holdings and their price sources. Read the live quantity and mark through each pair on every valuation.

## Detecting a stale array

Track the mapping identity and a mutation counter. Increment the counter when a holding is added, removed or replaced, including a clear or bulk update. One implementation uses a CPython dictionary watcher. In an engine that owns all changes, incrementing a counter in the portfolio’s mutation methods works if outside code cannot edit the mapping directly.

1. At valuation, compare both identity and counter with those saved at the last build. Rebuild if either differs. Replacing one position with another leaves the count of positions unchanged.
2. Populate both arrays in the reference iteration order. Hold strong references or guarantee equivalent lifetimes until the next rebuild. If a holding’s price source can be reassigned in place, invalidate on that assignment too.
3. Read each pair once to accumulate signed value and gross exposure in the ledger’s units. Preserve the reference summation order. If a custom holding supplies its own valuation method or watcher registration fails, use the ordinary valuation route.

## A replacement that preserves the position count

With ten shares marked at $101 and a short of five marked at $100, signed value is $510 and gross value is $1,510. Raise the first mark to $102 without changing membership. The next signed value should be $520 with no rebuild. Replace the short with two shares at $40. Signed and gross value must both become $1,100 after rebuilding.

Compare cached and ordinary valuations after every mutation, including a complete mapping swap. Count rebuilds per valuation and measure frequent trading separately. A global watcher counter can invalidate unrelated portfolios, eliminating the benefit when many accounts share a process.

## Research value

2 + 2 + 1 + 0 — An unchanged holding count can hide a new instrument and corrupt every subsequent valuation.

## Project evidence

- [Keeping current prices visible through a holdings cache](../../cases/study-holdings-array-invalidation.md)

## Related techniques

- [Testing portfolio conservation independently of the execution engine](../simulation/ledger-conservation.md)
- [Reusing instrument objects in high-frequency lookups](../simulation/symbol-interning.md)
- [Profiling the event loop by callback and opportunity](../simulation/callback-budget.md)
