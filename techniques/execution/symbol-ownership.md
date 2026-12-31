# Tracking independent strategies in a netted account

In a netted account, a broker position can represent several independent strategies. Maintain a signed position for every strategy and instrument, even when their sum is zero. At a common execution sequence, the internal positions plus any explicitly unattributed balance must equal the broker’s quantity.

Assign each order an owner before sending it. For combined orders, persist the allocation rule and the outstanding amount for each owner. One simple rule fills same-direction requests in stable priority order, advancing each owner only up to its remaining request. If opposite requests are crossed internally, record equal and opposite transfers at a common mark. Those transfers change internal ownership without generating broker fills or external cash.

## Closing one strategy’s position

Suppose the core owns 75 units and the intraday strategy has sold 25. The broker reports 50. Returning the intraday strategy to zero requires buying 25. After a partial purchase of ten, the strategy owns −15 and the broker should report 60. The remaining 15 already on order count toward the planned close. Selling the broker’s 50 at the outset would have removed the account’s net long instead.

Reconcile account gross from net holdings separately from the sum of absolute internal positions. At the outset those quantities were 50 and 100 units respectively. Use signed economic sensitivities when one component trades an inverse instrument.

## Recovery with open orders

Restore the owner map before servicing pending exits. If instruments belong exclusively to one strategy, include every proxy in its ownership set. Otherwise recover attribution from the order history. Leave unknown fills in a separate balance and suspend dependent actions until resolved. Test a restart with an inverse instrument already exiting, a fill on an unrelated order and a fully offset position. No owner should close another’s shares.

## Research value

2 + 2 + 1 + 1 — Overlapping strategies can sell each other’s holdings even with a correct aggregate ledger.

Reproducibility 2/2 — Run `python3 examples/execution/benchmark.py demo` and inspect `owner_exit`. It compares a defect and its repair on synthetic events.

## Project evidence

- [Net positions and risk-reducing orders](../../cases/orders.md)
- [Recovery of inverse positions and intraday history](../../cases/restart.md)

## Related techniques

- [Preventing a monthly rebalance from trading quarterly positions](../execution/schedule-ownership.md)
- [Reconciling quantities and total exposure](../execution/aggregate-reconciliation.md)
- [Preventing duplicate orders during delayed callbacks](../execution/partial-fills.md)
- [Reusing instrument objects in high-frequency lookups](../simulation/symbol-interning.md)
