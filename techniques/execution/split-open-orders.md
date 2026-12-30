# Rebasing open orders and cumulative fills across a split

At a split, express holdings, requested shares, cumulative fills and remaining orders in a common unit before placing another trade. Keep the raw execution log immutable. Attach an effective timestamp and action ID to the conversion and record which unit each inbound quantity uses.

Let `r` be new shares per old share. Multiply pre-action quantities by `r` and divide corresponding per-share prices by `r`. Confirm the broker’s treatment of outstanding orders because some tickets are canceled or reissued. Link replacement IDs and establish whether the new request carries the original total or only the outstanding remainder. Use already adjusted values directly.

## Reverse split during liquidation

Suppose a sale of 100 shares has filled 40. A one-for-two reverse split makes `r = 0.5`.

| Signed quantity | Before | After |
|---|---:|---:|
| Held | +60 | +30 |
| Original request | −100 | −50 |
| Cumulative fill | −40 | −20 |
| Still working | −60 | −30 |

Projected holdings are zero. Subtracting the old −40 fill from the new −50 request gives only −10 working. Selling another 20 would create a short. If the broker instead replaces the old ticket with one for the remaining 30, its new local cumulative fill starts at zero.

A late execution reported in old units needs conversion before reconciliation. Deduplicate it against the broker’s adjusted cumulative history so a delayed report cannot change holdings twice. Track fractional entitlements and cash adjustments separately under the declared rounding rule.

Restart on both sides of the effective time and replay the action twice. Check that quantities change once, economic value is preserved apart from recorded adjustments and no replacement order appears until the broker’s unit convention is known.

## Research value

2 + 3 + 1 + 1 — Adjusting the position without the working order changes exposure at a split.

Reproducibility 2/2 — Run `python3 examples/execution/benchmark.py demo` and inspect `split_rebase`. It compares a defect and its repair on synthetic events.

## Project evidence

- [Rebasing open orders and cumulative fills across a split](../../cases/study-split-open-orders.md)

## Related techniques

- [Preventing duplicate orders during delayed callbacks](../execution/partial-fills.md)
- [Reconciling quantities and total exposure](../execution/aggregate-reconciliation.md)
