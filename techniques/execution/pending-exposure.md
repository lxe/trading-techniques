# Bounding exposure when pending orders fill independently

An order can use risk capacity before it changes broker holdings. Compute the largest position reachable if outstanding purchases execute before sales, and the smallest if sales execute first. A zero net working quantity can hide both extremes.

## Bounds for a single instrument

Start from a holding H confirmed through a known execution sequence. Include any later confirmed fills once. Let B and S be nonnegative counts of shares still available to buy and sell across all live orders, including requests awaiting cancellation. Include a candidate order in these counts before approving it. Reconcile unknown fill quantities before calculating the bound or retain a conservative range of possible holdings.

| Measure | At a fixed positive mark P |
|---|---|
| Reachable share interval | `[H − S, H + B]` |
| Largest long value | `max(0, H + B) × P` |
| Largest short magnitude | `max(0, S − H) × P` |
| Maximum gross for this instrument | `max(abs(H − S), abs(H + B)) × P` |

Summing the last row across instruments gives a conservative account bound. Apply contract multipliers and currency conversion before summing. For separate strategy limits, repeat with each owner's orders and holdings. Only reduce a bound for mutual exclusion when the venue guarantees it through partial fills and cancellation races.

## A cancellation that has not settled

Suppose a cash portfolio owns 100 shares at $50, with 100 more on order to buy and 100 to sell. The projected final holding is 100 shares, yet the reachable interval is zero to 200. Another sale of 100 would permit a 100-share short. Request cancellation of conflicting orders and keep their reservations until acknowledged. A confirmed sale of 40 updates H to 60 and S to 60, leaving zero to 160 reachable.

Test the bound by replaying all partial executions in ten-share increments. Check cash independently because sale proceeds may be unavailable for purchases. Repeat with a lost mark, a position absent from the latest universe and a price rebound while short. A fixed-price calculation cannot bound moves between checks. With no defensible price bound, block increases that rely on that capacity and keep reporting the unresolved position.

## Research value

2 + 3 + 1 + 1 — Opposing orders can hide a short sale or a gross breach even when the net working quantity is zero.

Reproducibility 2/2 — Run `python3 examples/execution/benchmark.py demo` and inspect `gross_bound`. It compares a defect and its repair on synthetic events.

## Project evidence

- [Net positions and risk-reducing orders](../../cases/orders.md)
- [Out-of-order fills and incomplete restoration](../../cases/callbacks.md)

## Related techniques

- [Reconciling quantities and total exposure](../execution/aggregate-reconciliation.md)
- [Preventing duplicate orders during delayed callbacks](../execution/partial-fills.md)
- [Separating a short cover from a new long position](../execution/short-covers.md)
