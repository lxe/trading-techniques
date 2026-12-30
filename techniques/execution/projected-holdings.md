# Computing funding trims on planned positions

When the portfolio needs more cash, reduce the reserve position’s existing target by the additional funding need. Calculate the resulting order against confirmed holdings and signed working remainders. Keep a separate cash ledger because a planned sale cannot yet finance a purchase.

## Computing the outstanding sale

Let `base_target` be the reserve shares remaining after the original plan. Estimate net proceeds per share after costs. For a positive incremental cash shortfall, round the required sale up to an allowed lot and clamp the target at the minimum permitted reserve.

```text
extra_units = round_up_to_lot(extra_cash / net_proceeds_per_unit)
target = max(minimum_reserve, base_target − extra_units)
projected = held + sum(signed_working_remainders)
delta = target − projected
```

Use a fresh positive price. If fees are nonlinear, verify that the rounded sale funds the required amount. A negative delta requests a sale. If the target rises above projected holdings, first reconcile or cancel excess sales. Avoid sending an opposing buy while cancellation is unresolved.

## Recomputing after a cancellation

Suppose the account holds 1,000 reserve shares worth $10 each and is already selling 400 toward a target of 600. Another $1,500 of funding requires 150 more shares before fees. The revised target is 450 and the incremental order is −150.

If the first sale fills 250 and the remaining 150 are canceled, the account holds 750. With the second order still working for −150, projected holdings are 600. Another 150 must sell to reach 450, assuming the financing need is unchanged.

Persist the base target and the revised target under one plan ID. Replaying the same callback must leave the target at 450. Release the dependent purchase only after the account records usable proceeds. If the reserve floor prevents full funding, reduce or defer the purchase and record the unsatisfied amount.

## Research value

1 + 3 + 1 + 1 — A rebalance sized from stale holdings can double exposure while the first order is working.

## Project evidence

- [Net positions and risk-reducing orders](../../cases/orders.md)
- [Funding intraday trades with idle cash](../../cases/sweep.md)

## Related techniques

- [Separating a short cover from a new long position](../execution/short-covers.md)
- [Preventing duplicate orders during delayed callbacks](../execution/partial-fills.md)
- [Measuring simultaneous intraday losses across open positions](../validation/synchronized-adverse-excursion.md)
