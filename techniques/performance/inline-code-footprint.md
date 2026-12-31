# Reducing generated callback size by sharing uncommon paths

A compiler that inserts the full attribute lookup routine at each use can enlarge a trading callback hundreds of times over. Measure the machine code for the callback itself and identify branches repeated at every access site.

## Splitting the lookup

Keep a small record at each instruction with the observed type, type version, operation tag and one payload. If an offset, hash and getter pointer are mutually exclusive, store them in a union. Measure the record size on each target architecture.

Inline only the guards and the most frequent successful loads. For example, an object member can return a new reference if present, and a double member can be boxed directly. Route missing values, type changes, custom descriptors and other layouts to shared functions that the compiler cannot inline. The slow route must preserve normal exceptions and refresh the record only for supported types.

## Isolating the benefit

Generate three builds from identical source. Keep the original inlining policy in the first, move uncommon branches out of line in the second and compact the cache record in the third. Hold optimization flags and numerical helpers fixed. Compare cold compile time, callback code bytes, cache record bytes and warm throughput over the same input stream.

Include a workload that alternates types at one instruction. Frequent misses can make the extra function calls more expensive than the saved code space. Compare observable events and exception behavior before accepting a faster build. Smaller code alone cannot establish fewer instruction cache misses without counter measurements.

## Research value

2 + 3 + 1 + 1 — A lookup optimization can enlarge the callback enough to slow compilation and hurt instruction locality across many access sites.

Reproducibility 1/2 — Compare the reported module, callback and build measurements before and after the combined compiler revision.

## Project evidence

- [A smaller compiled callback after moving rare attribute paths](../../cases/study-inline-code-footprint.md)

## Related techniques

- [Caching attribute access in compiled Python callbacks](../performance/guarded-attribute-cache.md)
- [Reusing unchanged compiled modules across strategy variants](../performance/incremental-module-cache.md)
- [Combining a membership test and a dictionary read](../performance/single-dictionary-probe.md)
