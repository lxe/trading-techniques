# Rechecking deferred purchases after funding arrives

A deferred rebalance records the allocation that could not yet be reached because another trade was outstanding. Keep the requested allocation and its expiry, then recompute the executable quantity when the blocking event resolves. Replaying the original order can spend funds that another strategy already consumed.

## What to reevaluate

Attach a decision ID, owner, instrument group, target, risk policy version, execution window and blocking order IDs to each deferred action. At every relevant fill, cancellation, rejection or scheduled retry, run the following checks against a consistent account snapshot.

1. Look up the latest valid decision for this owner. Discard superseded increases. A crash can invalidate an entry even if the account still owns zero shares. Keep a required exit separate from the expired purchase.
2. Refresh the actionable price and any market inputs required to release risk. A fresh price for the stock does not establish that the index controlling entry is fresh.
3. Recompute the remaining target after confirmed and still-reserved purchases. Independently calculate account cash, account gross capacity and group capacity. Count outgoing holdings until sold and include other proxies for the same allocation.
4. For a permitted long purchase use the smallest of those dollar limits and the remaining target value. Allow for fees, round down to whole lots and reserve the order before advancing another deferred action. Preserve an outstanding target when only part fits and the execution window remains open.

## A rotation with room in the account

Assume $100,000 of equity, a stock limit of $24,000 and $20,000 of outgoing stocks whose sale failed. Even with $30,000 spendable, a replacement stock at $100 can receive at most 40 shares before fees. If 15 are already working, at most 25 additional shares fit. A later $12,000 sale increases stock headroom by $12,000, subject to the other checks.

Repeat with the sale delayed until after a market decline cancels new entries. Expect no replacement even if funding is now ample. In a third run keep the market unchanged and deliver the sale twice. The second report must leave the order count and residual unchanged.

## Research value

2 + 3 + 1 + 1 — Rechecking the decision and its allocation at release prevents a delayed sale from funding an obsolete or oversized purchase.

Reproducibility 2/2 — Run `python3 examples/execution/benchmark.py demo` and inspect `cash_release`. It compares a defect and its repair on synthetic events.

## Project evidence

- [Net positions and risk-reducing orders](../../cases/orders.md)
- [Out-of-order fills and incomplete restoration](../../cases/callbacks.md)

## Related techniques

- [Computing funding trims on planned positions](../execution/projected-holdings.md)
- [Bounding exposure when pending orders fill independently](../execution/pending-exposure.md)
- [Switching between proxies without doubling exposure](../execution/instrument-migration.md)
