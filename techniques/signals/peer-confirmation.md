# Testing whether a second index confirms a breakout

A peer confirmation rule asks whether a second market supports an entry that already qualified in the primary market. Use a preselected pair of liquid funds or futures tracking the indices. A published index level alone has no trade volume from which to calculate a volume-weighted price.

## One illustrative veto rule

At each scheduled primary breakout, obtain the peer's latest completed price and cumulative sum of price times size divided by total size from the regular-session open. Use the same session definition in both markets. Include only trades received by the decision. For example, require positive session volume, complete coverage and a peer price no older than one minute.

For a new long, allow the primary order when the peer price is at or above its volume-weighted average. For a short, require at or below. Equality passes in either direction. Block new exposure if the peer is unavailable and record that state separately from disagreement. Continue to process every protective exit. Send an accepted entry to the next executable quote.

## Measuring a veto

Suppose the primary index closes a checkpoint above its upper band and the peer last traded at 401.10. If cumulative dollar volume divided by cumulative shares gives 401.35, the peer vetoes the long. Now record what happened to that specific excluded position under the original exit rule. Its contribution measures the immediate effect of the veto. A full replay also captures whether skipping the trade freed buying power for another order.

Two broad indices can share many constituents and react nearly identically to macro news. Their agreement on all days is less important than their agreement conditional on an eligible entry. A filter that almost never disagrees has little opportunity to distinguish good and bad breakouts. One unusual veto can then dominate several years of reported gains.

Count proposed, confirmed, vetoed and missing-peer entries by direction and session hour. Verify that no exit was blocked. Compare the return distribution of vetoed trades with confirmed trades matched on primary breakout size and volatility. Test the confirmation separately from any new stop or sizing change.

## Research value

1 + 2 + 1 + 1 — Counting vetoes reveals whether the second instrument supplies meaningful information.

## Project evidence

- [Testing whether a second index confirms a breakout](../../cases/study-peer-confirmation.md)

## Related techniques

- [Breakout bands by time of day](../signals/checkpoint-breakout.md)
- [Counting decisions a rule actually changes](../design/intervention-counts.md)
