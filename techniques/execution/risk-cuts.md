# Giving protective reductions priority over turnover rules

A protective cap limits the exposure a strategy may retain. Carry the cap, its reason and its effective time through order netting. Evaluate emergency reductions and constraint repairs before applying minimum trade sizes or turnover tolerances to routine rebalances. A cap alone never authorizes an increase.

For a symmetric limit of `C` shares and confirmed holdings `H`, the protective target is `min(C, max(−C, H))`. Round the allowed absolute holding down to a valid lot. A long position already below the cap therefore stays unchanged. If the policy also changes permitted direction, apply its separate direction rule.

## A pending buy during a risk cut

Suppose 40 shares trade at $100 and the routine minimum adjustment is $500. A normal target of 38 would suppress a $200 sale. A protective ceiling of 38 requires the sale. If five shares are on order to buy, request cancellation and retain the protective instruction.

- A confirmed cancellation with no fill leaves 40 held. Sell two.
- A late full fill leaves 45 held. Sell seven.
- If a two-share sale is already working after that fill, only five more remain to be sold.

Recompute after each event using reconciled quantities. Keep a protective cover for a short distinct from a new long purchase. A stale price or trading halt can block a new order without making the reduction complete.

Persist the active cap until a defined release condition holds. Retry blocked reductions with bounded backoff. Test a stronger emergency cap after repeated routine rejections, then restart before the next attempt. Repeated callbacks must neither multiply working sales nor forget the outstanding reduction. Check the total shortfall across names as well, since twelve individually suppressed $400 cuts leave $4,800 of excess exposure.

## Research value

2 + 2 + 1 + 1 — A routine order threshold can suppress an urgent position reduction.

Reproducibility 2/2 — Run `python3 examples/execution/benchmark.py demo` and inspect `emergency_cap`. It compares a defect and its repair on synthetic events.

## Project evidence

- [Net positions and risk-reducing orders](../../cases/orders.md)
- [Trend whipsaw and inactive allocations](../../cases/trend.md)

## Related techniques

- [Separating a short cover from a new long position](../execution/short-covers.md)
- [Reconciling quantities and total exposure](../execution/aggregate-reconciliation.md)
