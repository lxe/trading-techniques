# Restoring unsettled purchase restrictions after a restart

A conservative simulation may reserve every newly purchased unit against resale until a specified settlement boundary. This policy can restrict more inventory than a model that traces the actual funding source. Define the policy and settlement calendar explicitly before comparing the two models.

## Recording the restricted units

Maintain a table keyed by account, instrument and release date. For each confirmed purchase, determine the trade date from the execution and calculate its release using the applicable calendar. Add the filled units to that bucket. Keep an execution identifier or a cumulative quantity per order version so a ticket and a delayed callback cannot both book the purchase.

Persist the updated buckets and deduplication state together before the next sale can be submitted. After an interruption, restore a clean snapshot, reconcile missed executions and prune only buckets whose release boundary has passed. If a fill callback is missing, match the terminal ticket with holdings and execution history before recording the purchase. Preserve unresolved quantities until the evidence agrees.

For a long-only model, available sale quantity equals confirmed holdings minus restricted units and remaining working sells, floored at zero. Round down to the permitted lot. A pending buy contributes nothing until filled.

## A trading session without settlement

Suppose 40 unrestricted shares are held before an 80-share purchase on Friday. The model permits trading on Monday but schedules the next settlement for Tuesday. If ten shares are already working for sale, the available quantity is `120 − 80 − 10 = 30` throughout Monday. With no further activity it rises to 110 on Tuesday.

Restart after the purchase, again on Monday and once at Tuesday’s release boundary. Replay the same terminal ticket and late callback after each restore. Require exactly one 80-share restriction and exactly one release. Separately interrupt persistence between recording the fill and saving its identifier. Recovery must either reconstruct the pair or block further sales until reconciled.

## Research value

2 + 3 + 2 + 1 — A session reset or missed callback can release newly purchased units before the modeled settlement boundary.

Reproducibility 2/2 — Run `python3 examples/execution/benchmark.py demo` and inspect `resale_limit`. It compares a defect and its repair on synthetic events.

## Project evidence

- [Preserving dated purchase restrictions across trading sessions](../../cases/study-durable-resale-restrictions.md)

## Related techniques

- [Tracing settled funds through each purchase](../execution/settlement-replay.md)
- [Preventing duplicate orders during delayed callbacks](../execution/partial-fills.md)
- [Rebuilding rolling indicators and pending risk state](../simulation/restart-state.md)
