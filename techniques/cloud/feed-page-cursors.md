# Keeping paginated history requests on one market feed

A historical bars request may span many symbols and pages. Keep the continuation cursor attached to the exact query that created it. Switching from consolidated data to a single exchange changes which observations exist and can invalidate the meaning of a page boundary.

## Freeze the query and resume point

Build a request key from the ordered symbol batch, feed, resolution, interval bounds and their inclusivity, adjustment basis, sort direction and page limit. Compute exchange-local start and end instants with the calendar for each date, then serialize them with their actual UTC offsets. A fixed winter offset in a summer request can shift the opening window.

For each successful page, stage the rows, actual provider, request key, checksum, per-symbol row counts and next cursor in one durable update. Retry an interrupted read using its original cursor. Collapse exact replays by source and observation key while preserving conflicting revisions for investigation. Reject repeated continuation tokens and responses for a different feed.

A batch of 30 symbols with a 10,000-row limit can exhaust a page on early symbols in the server's sort order. Delay judgments about missing symbols until the cursor chain ends. Check calendar coverage for every requested symbol, including symbols absent from every page.

## Simulate a mid-request refusal

Suppose the first consolidated page succeeds and the second fails because the requested window is unavailable. Keep the consolidated prefix marked incomplete. If a single-venue sensitivity test is allowed, start its own query with an empty cursor and retain the two histories separately. A generic HTTP failure alone cannot identify a market-data entitlement problem.

Run the importer against fixtures that replay page one, omit a symbol, return a short page with a continuation token and change the adjustment mode on restart. The first case should preserve counts, the second should flag the missing instrument, the third should continue and the last should create a separate request key.

## Research value

1 + 2 + 1 + 0 — Switching providers midway through a cursor can produce a full-looking history with inconsistent coverage.

## Project evidence

- [Batched daily and single-symbol minute requests](../../cases/cloud-feed-page-cursors.md)

## Related techniques

- [Resolving overlapping market feeds with explicit precedence](../data/feed-precedence.md)
- [Resuming metered data acquisition from an immutable raw cache](../data/vendor-download-manifest.md)
- [Rebuilding intraday checkpoint histories before the first decision](../cloud/checkpoint-warmup.md)
