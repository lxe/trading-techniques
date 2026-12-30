# Running a stateful multi-session replay in one Zig call

Move the entire chronological account loop into compiled code when one fill affects the next order. This removes interpreter crossings for each event while retaining the dependencies between holdings, cash and later decisions. Keep the supported event schedule explicit. A callback that can trade between the supplied checkpoints requires a different loop.

## Interface and storage

Expose one function through the C calling convention. Pass read-only market buffers, a structure of scalar settings, optional daily weights and caller-owned output buffers. Use fixed-width integers and check structure sizes, field offsets, array lengths, strides and symbol indices on both sides. Retain the backing arrays until the call returns.

One Zig implementation kept fixed arrays for positions, temporary intraday positions and pending quantities, with space for 64 instruments. Reject any larger universe before entering that loop. Initialize all account state once per call. Allocate daily equity and cash outputs up front so the inner loop needs no heap allocation.

## Sequencing the rebalance

For each live session, post scheduled cash events, run intraday entries and exits and update the ledger after each fill. At rebalance, mark the portfolio once at decision prices and freeze signed order quantities in a separate array. In a sell-first model, execute negative quantities in the declared instrument order, then positive quantities. Apply funding checks and fees at each execution and value the resulting holdings at the close.

For example, sell ten shares at $50 and buy ten at $49 with $1 per fill. Starting from zero cash, the sale releases $499 under immediate settlement and the purchase leaves $8. Reversing the sequence would reject the buy under a cash-only rule. Test both orders, a shortened session and two consecutive calls sharing market buffers.

A prepared synthetic workload of 3,017 sessions and 21 instruments recorded a median native call of 2.70 ms over 100 repetitions with order capture off. Measure packing and detailed output separately. Compare an audited run against the reference event by event before using the faster route for a sweep.

## Research value

2 + 3 + 1 + 1 — Moving the whole account loop into native code removes repeated calls across languages while preserving the effect of earlier fills on later orders.

## Project evidence

- [Timing a prepared multi-session Zig loop](../../cases/study-native-account-loop.md)

## Related techniques

- [Batching independent fill calculations across a native boundary](../simulation/native-broker-batches.md)
- [Packing fixed decision and fill snapshots for repeated simulations](../simulation/packed-market-replay.md)
- [Testing portfolio conservation independently of the execution engine](../simulation/ledger-conservation.md)
