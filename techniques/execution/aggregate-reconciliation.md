# Reconciling quantities and total exposure

Reconciliation compares actual holdings against the strategy’s intended quantities and estimates how far the account will be from those targets if outstanding orders fill. Take a snapshot after processing executions through a known sequence number. Include every instrument in the target, broker positions or working orders, even when the instrument left the trading universe.

For each instrument record signed target units `T`, confirmed holdings `H`, and signed, unfilled order quantities `W`. Use positive quantities for purchases. Multiply by `V`, the contemporaneous price times contract multiplier and conversion rate into account currency.

| Quantity | Calculation | What it measures |
|---|---|---|
| Current error | `(H − T) × V` | Exposure already held above or below target |
| Projected error | `(H + sum(W) − T) × V` | Residual after every working order fills |
| Current gross | `abs(H) × V` | Absolute value of the holding |

Sum signed errors by component and sum their absolute values separately. A $600 excess and a $600 shortfall cancel directionally but require $1,200 of turnover to correct. Compute account gross from net holdings per instrument. For risk limits also consider outcomes in which buys fill before sells or vice versa. Netting pending orders alone conceals those paths.

## Small deviations across many positions

Suppose four positions each target $8,000 and hold $7,700. A $400 per-position tolerance suppresses every adjustment despite a $1,200 total shortfall. If two positions each have $200 of purchases working, the projected shortfall is $800. Compare that remainder to a separate portfolio tolerance before submitting new orders.

A missing target means zero only for a complete and valid target snapshot. An incomplete ranking or an unmapped holding needs investigation. Retain it on the report, flag stale valuations and block additions that depend on an unknown gross. Test by halving every holding without changing any symbols, then cancel a partially filled order and reconcile again.

## Research value

0 + 2 + 0 + 1 — Small per-name differences can add up to an unintended portfolio exposure.

## Project evidence

- [Net positions and risk-reducing orders](../../cases/orders.md)
- [Out-of-order fills and incomplete restoration](../../cases/callbacks.md)

## Related techniques

- [Giving protective reductions priority over turnover rules](../execution/risk-cuts.md)
- [Tracking independent strategies in a netted account](../execution/symbol-ownership.md)
- [Testing portfolio conservation independently of the execution engine](../simulation/ledger-conservation.md)
- [Rebasing open orders and cumulative fills across a split](../execution/split-open-orders.md)
