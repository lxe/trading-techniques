# Combining a membership test and a dictionary read

A strategy often checks whether a symbol is present before fetching its latest bar. On a hit, `if symbol in bars: bar = bars[symbol]` performs two lookups. For an ordinary dictionary keyed by stable identifiers, use a single lookup that distinguishes absence from a stored value.

```python
missing = object()
for symbol in universe:
    bar = bars.get(symbol, missing)
    if bar is missing:
        continue
    consume(symbol, bar)
```

The sentinel must be private to the loop and distinct from every legal value. A truth test would also discard zero volume, a false trading flag or an explicit missing-data marker. If 900 of 1,000 requested symbols are present, this changes 1,900 dictionary lookups to 1,000. The effect on elapsed time depends on key hashing, call overhead and the work inside `consume`.

## Applying the change in generated code

A compiler can recognize adjacent membership and subscript operations using the same mapping and key variables. Advance past whitespace and comments only. Reject a match if a callback, assignment or branch can intervene. A native helper for an exact Python dictionary should return three states. On success, retain the value before any other operation can mutate the dictionary. On a miss, take the original absent branch. Propagate lookup exceptions through the original error path.

Keep both operations for a custom mapping that can override membership and indexing separately. Even an exact dictionary can contain keys whose hash or equality method has side effects. Restrict automatic fusion to known key domains where eliminating a second comparison is safe.

Test a zero, a stored null, an absent key and a key whose hash raises. Add a custom mapping that counts calls and a branch that mutates the dictionary between operations. Verify the compiler leaves those sites alone. Measure the fraction of sites eligible and the hit rate before investing in a generated-code rewrite.

## Research value

1 + 1 + 0 + 0 — A single dictionary probe saves repeated hashing only where membership and indexing have compatible behavior.

## Project evidence

- [Fusing adjacent symbol lookups in generated code](../../cases/study-single-dictionary-probe.md)

## Related techniques

- [Reusing instrument objects in high-frequency lookups](../simulation/symbol-interning.md)
- [Caching compiled strategies by source dependency and toolchain](../simulation/compiled-dependency-cache.md)
