# Modeling nonlinear commissions at the order level

A commission minimum and a cap based on traded value make the grouping of fills part of the fee model. Define whether the schedule applies to a parent order, each child order or each execution. Assign a stable fee-group ID before calculating any charge.

For an illustrative schedule in dollars and shares, maintain total executed shares `Q = sum(abs(q))` and executed value `N = sum(abs(q) × fill_price)` for each group. No execution means no fee. Otherwise compute the total due as

```text
due = min(0.01 × N, max(1.00, 0.005 × Q))
debit_now = due − already_charged
```

After each unique fill, post only the incremental debit. Accumulate exact amounts and round at the specified billing boundary. On cancellation, finalize the executed portion. A corrected fill requires recomputing the group and may generate a credit. Record whether a cancel-and-replace starts a new group.

## The minimum and the cap

At $200 a share the unrounded fees for 199, 200 and 201 shares are $1, $1 and $1.005. One $15.50 share instead incurs $0.155 because the 1% cap applies after the minimum. Test prices immediately below and above $100 for a single share to cross that boundary.

Under per-parent billing, four fills of 50 shares each at $200 debit $1 on the first fill and zero on the next three. Four independent 50-share orders cost $4. Split the same execution stream both ways and reconcile the $3 difference to ending cash. A sell has the same fee magnitude under this schedule, deducted from its proceeds.

## Research value

1 + 2 + 1 + 1 — Order minimums can change the sign of improvements in small accounts.

## Project evidence

- [Modeling nonlinear commissions at the order level](../../cases/study-commission-boundaries.md)

## Related techniques

- [Separating spread, slippage and borrow](../execution/cost-ladder.md)
- [Testing account size with discrete positions](../portfolio/scale-ladder.md)
