# Preventing a monthly rebalance from trading quarterly positions

When strategies share an account, a position can drift from its quarterly target without needing a trade today. A daily reconciliation loop that compares every holding to every last target can turn a quarterly rule into a daily rebalancer.

Separate the inventory needed for valuation from the positions eligible for routine correction. If the monthly strategy owns A and B and the quarterly one owns B and C, a monthly event can adjust A and the monthly contribution to B. Preserve the quarterly contribution to B and leave C alone. Compute the combined order only after both decisions. Keep C in the risk and funding calculations.

Apply the schedule to every step that could request an order. Excluding C only from the buy loop still permits a sell, a fallback allocation or a mismatch that repeatedly schedules another pass. A stale symbol with zero quantity and no open order should not keep the repair loop alive.

Exercise an ordinary drift day, a monthly selection, a quarterly selection and an emergency cut using identical starting positions. Require no routine adjustment to C in the first two, an allowed change in the third and a protective reduction in the fourth. Repeat with an unresolved sale. A scheduled pause must never silence fill handling or broker reconciliation.

## Research value

3 + 3 + 2 + 1 — Filtering final orders alone leaves a daily mismatch detector free to restart an otherwise dormant allocation.

Reproducibility 1/2 — Compare the reported fill and reconciliation counts. The revisions also changed trading limits, so the fill change cannot isolate scheduling alone.

## Project evidence

- [Daily repair attempts on a quarterly stock basket](../../cases/study-schedule-ownership.md)

## Related techniques

- [Tracking independent strategies in a netted account](../execution/symbol-ownership.md)
- [Recovering fills that disappear from the open-order list](../execution/terminal-ticket-recovery.md)
- [Testing repeated risk reductions before indicators warm up](../validation/repeated-protective-sweep.md)
