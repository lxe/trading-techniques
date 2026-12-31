# Mining a backtest critique for reproducible failure tests

A practitioner discussion is useful when it exposes a way the simulator could be wrong. Extract each criticism as a test with an input, expected behavior and observation that would disprove the explanation. Keep reported outcomes separate from tests actually run on your implementation.

## Record what the collector actually read

Save one row per search result with the query, retrieval time and thread ID. Keep a separate record of each post or comment you retrieved. A listing can advertise hundreds of comments even when the collector saved only the first page.

Join listings to the saved posts by thread ID. Include threads opened directly from another discussion. When a second search finds the same thread, keep both discovery paths and count the discussion once. Deduplicate replies by comment ID when available. If the export contains only text, compare normalized strings within each thread and label the result as a text count. Two people can write the same reply, and a clipped excerpt can look like a different comment.

Reconcile the saved discussions against the published sources before filtering by keywords. A thread about two strategies trading against each other can be relevant to order routing even if its title contains none of the words in a backtesting keyword list.

## Follow the replies that change the claim

Collect the initial post, corrections and author follow-ups together. Search inside long threads for concrete phrases such as “unmatched,” “after costs,” “one bar later,” “holiday” and “open positions.” Record which replies proposed a change and which reported a rerun. Preserve the denominator, clock, instrument and sizing convention when stated. Record missing details explicitly.

A public discussion reported 34 unmatched trades out of 4,666. The breakdown suggests a compact regression suite even without access to those trades.

| Proposed cause | Constructed fixture | Expected check |
|---|---|---|
| Short session | Move the close to 13:00 and keep a 15:30 entry callback. | The entry is ineligible. Check the separately scheduled flattening order. |
| Exact threshold | Set the signal equal to the band, then one price tick above. | A strict greater-than condition fires only on the second value. |
| Warmup | Supply nine completed bars for a ten-bar rule, then add the tenth. | Record insufficient history before the tenth bar arrives. |
| Closing window | Place a delayed order at the last eligible observation. | Record expiry or deferral according to the declared policy. |

## Verify the explanation on an independent run

Match expected and observed actions by instrument, decision time, direction and occurrence number. Inspect both unmatched sides. Classify each discrepancy once under a primary cause, retaining other contributing flags. Report denominators by session type. Seventeen holiday-related mismatches have a different interpretation among twenty eligible holiday trades than among two thousand.

Fix one suspected cause at a time and rerun the affected fixtures plus ordinary sessions. An improved match rate without an explanation for the remaining rows leaves the audit open.

## Research value

1 + 2 + 1 + 0 — An unexplained match percentage can be converted into targeted regression fixtures without adopting the poster’s performance claims.

## Method reference

- [Critiquing ten intraday strategy backtests, 2012–2026](https://www.reddit.com/r/algotrading/comments/1ytftrt/)

## Project evidence

- [Unmatched trades in a public discussion](../../cases/corroboration-forum-test-mining.md)

## Related techniques

- [Checking for conflicting orders while cancellation is pending](../execution/pending-exposure.md)
- [Counting independent studies across papers, repositories and forum threads](../corroboration/citation-families.md)
- [Separating signal sampling times from execution latency](../validation/decision-clock-shifts.md)
- [Checking accelerated simulation against a reference](../simulation/differential-replay.md)
