# Invalidating compiled global lookups on module reload

A compiled callback can keep a separate cached value at each global name lookup. When the same process loads a new strategy module, changing the watched dictionary can invalidate every site even if neither dictionary received a recent write.

## A failure that needs two lookup sites

Warm sites A and B in the first run with a global threshold of 0.3. Both save generation 8. Replace the module with one using 0.7. Site A notices the changed dictionary and registers the new one. If registration only changes a shared dictionary pointer, site B now sees the expected dictionary and generation 8. Its cached value can still be 0.3.

Advance the shared generation on every successful watcher registration as well as on mutations. Site A then saves generation 9, while B must refill. An alternative is to bind each slot to its own dictionary identity and generation. Preserve object lifetimes and guard against address reuse.

## Checking initialization and fallback

Initialize the unregistered generation to a sentinel that cannot match a zero-filled cache slot. Cache a lookup only after registration succeeds. Use ordinary language lookup when tracking is unavailable. A name resolved through built-ins depends on a second namespace. Track that namespace too or bypass caching for those names.

Run both lookup orders across repeated imports, then rebind and delete the global while the module remains loaded. Check results and missing-name exceptions against the interpreter. A reload of identical source tests reuse but can hide a stale value. Force distinct thresholds in the stronger fixture.

## Research value

3 + 3 + 1 + 1 — Updating a shared dictionary pointer can validate stale values in other lookup sites unless registration also advances the generation.

## Project evidence

- [Re-registering a module dictionary between compiled runs](../../cases/study-reload-global-cache.md)

## Related techniques

- [Isolating sibling imports between strategy variants](../simulation/strategy-import-isolation.md)
- [Caching attribute access in compiled Python callbacks](../performance/guarded-attribute-cache.md)
- [Generating reversible source variants for backtest sweeps](../simulation/variant-isolation.md)
