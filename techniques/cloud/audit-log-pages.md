# Reassembling paged cloud logs without losing repeated events

A paged log export is usable for order reconstruction only when repeated messages survive and page boundaries leave no gaps. Establish what the service counts before interpreting a short result as the end of the stream.

## Determine the page contract

Use a completed mock run with consecutively numbered messages and a known last marker. For a range starting at zero and ending at 199, an inclusive endpoint returns 200 entries and the next start is 200. An exclusive endpoint returns 199 entries and the next start is 199. Confirm the convention with a second page whose first and last messages are known.

Prefer a continuation token if provided. Otherwise record the requested interval, observed positions and next offset per response. When the service caps page length below the requested count, follow its continuation rule. Treat a repeated token, a malformed response or exhaustion of a local line budget as an incomplete export. Validate the response schema before treating an empty array as authoritative.

## Preserve event identity

Store the original ordinal or event sequence, timestamp, message type and body. Two identical fill messages at distinct ordinals are two observations. On a retry, collapse matching copies of the same ordinal and flag conflicting payloads. If only filtered results are available, offsets can be relative to each query. Keep those streams separate unless they share an event key.

For example, 401 lines with page size 200 require three data pages under the inclusive convention. Put identical text at ordinals 199 and 200, then deliver the second page twice. The reconstructed run must contain 401 events and both identical lines. Remove the final marker and prevent the collector from reporting completeness.

Targeted initialization or annual summaries can still support a narrow configuration check when the full log is unavailable. Record that scope so the same export cannot later be mistaken for a complete order history.

## Research value

1 + 2 + 1 + 0 — Text deduplication can hide genuinely repeated actions at exactly the boundary under investigation.

## Project evidence

- [Range and query limits in cloud log exports](../../cases/cloud-audit-log-pages.md)

## Related techniques

- [Recovering cloud runs across capacity limits and delayed results](../cloud/remote-run-lifecycle.md)
- [Decoding cloud equity charts into session returns](../cloud/chart-session-map.md)
- [Checking accelerated simulation against a reference](../simulation/differential-replay.md)
