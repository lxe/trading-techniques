# Indexing minute bars by instrument and trading session

Index a minute archive by instrument and exchange session so a short replay can jump to the relevant bars. Assign the session using the instrument’s trading calendar before sorting. An overnight session may span two civil dates.

Sort by instrument ID, session ID and minute availability time. Preserve the original timestamps within each group so missing minutes remain visible. Build the index in one pass over the sorted arrays.

```python
start = 0
while start < len(keys):
    end = start + 1
    while end < len(keys) and keys[end] == keys[start]:
        end += 1
    index[keys[start]] = (start, end - start)
    start = end
```

Here `keys` contains only instrument and session pairs. Read the half-open range `[start, start + length)`. An absent pair returns an empty slice. Row zero is a valid offset, so a dense table should use zero length to denote absence. Use a sparse map for instruments with little overlapping history. Choose an offset type large enough for the full archive.

## Rebuilding after a backfill

Suppose A has three bars on Monday and two on Tuesday. B has four on Tuesday only. Tuesday’s slices are `[3,5)` and `[5,9)`. Inserting one earlier A bar moves both offsets. Publish the sorted buffers and their index under one version to prevent stale offsets.

Verify every slice against a direct filter, including the final group and the empty archive. The lengths must sum to the total row count. Compare a later replay before and after a backfill with its warmup interval held fixed.

## Research value

1 + 2 + 1 + 1 — Session offsets avoid repeated searches and keep shortened sessions distinct.

## Project evidence

- [Indexing minute bars by instrument and trading session](../../cases/study-session-offset-index.md)

## Related techniques

- [Checking which components ran during a stress window](../validation/stress-coverage.md)
- [Testing history queries at the decision clock](../data/history-boundary.md)
