# Serving history slices without building a full data frame

Serve repeated history requests from sorted per-instrument arrays. Return read-only views of the requested columns and build a full indexed table only for callers that need table operations such as joins.

Index each row by availability time and event sequence. For a query strictly before a cutoff, a lower-bound search finds the first excluded row. For a query through the cutoff, an upper-bound search includes matching rows. Apply this separately to each instrument because missing sessions change the offsets.

```python
end = bisect_left(keys, cutoff)  # strictly earlier observations
start = max(0, end - count)
values = close[start:end]
```

Validate a nonnegative count first. An end of 220 with 130 requested rows returns indices 90 through 219. This answers a request for the last 130 observations. A request for 130 exchange sessions needs calendar boundaries and an explicit missing-row convention instead.

## Avoiding hidden copies

For 100 instruments and 130 rows each, five eight-byte fields occupy 520,000 bytes before indexes. Reading only closes visits 13,000 values. Keep the source buffers alive while a view is in use. Copy small retained audit records so they cannot pin a large market store.

Compare empty histories, mixed lengths and exact cutoffs with the original table implementation. Preserve index ordering, missing values and field types when materializing. Count table builds. Array reads should trigger none, and two unsupported operations on the same immutable result should share one materialization. A caller requesting mutable data needs a private copy.

## Research value

1 + 2 + 1 + 0 — A bounded view saves copying but must not expose later observations through its backing array.

## Project evidence

- [Serving history slices without building a full data frame](../../cases/study-lazy-history-views.md)

## Related techniques

- [Testing history queries at the decision clock](../data/history-boundary.md)
- [Checking accelerated simulation against a reference](../simulation/differential-replay.md)
