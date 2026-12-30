# Advancing historical universe records with monotone cursors

Use one cursor per asset to serve chronological universe selections. Sort each asset’s records by availability timestamp and delivery sequence. Retain the observation date separately so a delayed publication cannot be read before it arrived. Initialize the cursor to the first unread row.

```python
while i < len(rows) and rows[i].available_key <= decision_key:
    i += 1
candidate = rows[i - 1] if i else None
```

The inclusive comparison assumes that deliveries through the indicated event sequence are visible. Use a strict boundary for a decision before tied updates. This lookup is appropriate when each row is a complete current observation. For corrections to older periods, maintain versions by observation date and select the latest eligible period after applying revisions.

## Staleness and repeated calls

Suppose Thursday and Friday closes are available before Monday’s open. A Monday pre-open call stops at Friday even if the archive contains Monday’s eventual close. Calling again at the same cutoff returns the same observation. If Monday’s row never arrives, Tuesday’s call still finds Friday. Apply an explicit age rule in trading sessions before testing price or volume eligibility.

Save immutable values when logging selections. A mutable record reused tomorrow can change yesterday’s audit. Reset cursors or seek by binary search whenever a new fold starts earlier than the preceding query.

Compare selected IDs and observation timestamps to independent as-of searches on irregular histories with holidays, suspensions and newly listed instruments. Repeat one date, rewind a fold and change future prices. Each row should advance at most once during a forward pass, with an additional eligibility check per active asset and decision.

## Research value

1 + 1 + 0 + 0 — A forward cursor speeds membership lookup while preserving date boundaries.

## Project evidence

- [Advancing historical universe records with monotone cursors](../../cases/study-universe-date-cursor.md)

## Related techniques

- [Testing history queries at the decision clock](../data/history-boundary.md)
- [Distinguishing an empty selection from missing data](../data/universe-quorum.md)
